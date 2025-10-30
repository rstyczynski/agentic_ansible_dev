# Ansible - python info

version: 1
status: Progress

Tool collecting information about Python install base to make sure host is ready to run Ansible.

## Instructions for the Implementor

Follow rules/ANSIBLE_DEV_RULES_v2.md document for information about implementation process and the contract between the Product Owner and the Implementor. Especially notice chapter ownership rules and editing policies.

Follow rules/ANSIBLE_BP_v2.md document for information about Ansible Best Practices.

You HAVE TO obey both documents without exceptions.

## Implementation Plan

This chapter is owned by the Product OWner. The Implementor NEVER changes this chapter. Product owner owns `Status` line under phase chapter inserting here design state according to implementation's state machine defined in rules/ANSIBLE_DEV_RULES.md. Implementor NEVER touches the status, but his actions are driven by the status.

### Phase 0 - Prerequisites

Status: Accepted

Document perquisites. Prepare guided documentation with commands leading to prerequisite execution. Operator will copy/paste required command lines.

### Phase 1 - Core functionality

Status: Accepted

Build role that collects information about Python install base. The role belongs to `unixtools` collection and returns list of all python versions available on the system.

Arguments:

- none

Idempotency: no

## Tools and libraries

No specific requirements.

## Design

This chapter is owned by the Implementor. Product Owner exceptionally may insert slight changes. Product owner owns `Status` line under phase chapter inserting here design state according to design's state machine defined in rules/ANSIBLE_DEV_RULES.md. Implementor NEVER touches the status, but his actions are driven by the status.

### Phase 0 - Prerequisites

Status: Accepted

#### Overview

This phase documents all prerequisites required to develop and use the python_info role. Operators will receive step-by-step commands to prepare their environment.

#### Prerequisites Documentation Structure

The prerequisites will be documented in a `PREREQUISITES.md` file with the following sections:

1. **Python Virtual Environment Setup**
   - Create `.venv` directory in project root
   - Activate virtual environment
   - Verify Python version compatibility

2. **Ansible Installation**
   - Install Ansible in virtual environment
   - Verify Ansible version

3. **Collection Dependencies**
   - Create `requirements.yml` with necessary collections
   - Install collections using `ansible-galaxy collection install`

4. **Python Dependencies**
   - Create `requirements.txt` with necessary Python packages
   - Install Python packages using `pip install`

5. **Development Tools**
   - Install ansible-lint for code quality
   - Install Molecule for testing
   - Configure Molecule for the environment

6. **Git Configuration**
   - Add `.venv` to `.gitignore`
   - Verify repository is clean

#### Deliverables

1. `PREREQUISITES.md` - Comprehensive prerequisite guide with copy-paste commands
2. `requirements.yml` - Ansible collection dependencies
3. `requirements.txt` - Python package dependencies
4. `.gitignore` - Updated with `.venv` and other necessary exclusions

#### Command Examples Structure

Each prerequisite section will provide:

- Purpose explanation
- Platform-specific commands (Linux/macOS where applicable)
- Verification commands to confirm successful setup
- Troubleshooting notes

**Example format**:

```markdown
## Python Virtual Environment Setup

### Purpose
Create isolated Python environment for Ansible development.

### Commands
# Create virtual environment
python3 -m venv .venv

# Activate (Linux/macOS)
source .venv/bin/activate

# Activate (Windows)
.venv\Scripts\activate

### Verification
python --version
which python
```

#### References

- ANSIBLE_BP_v2.md: Dependencies (lines 20-36)
- ANSIBLE_BP_v2.md: Documentation (lines 137-142)

### Phase 1 - Core functionality

Status: Accepted

#### Overview

This phase implements an Ansible role within the `unixtools` collection that discovers and returns all Python versions installed on a target system. The role is non-idempotent as it gathers fresh information on each execution.

#### Project Structure

The project follows Ansible best practices with clear separation between collection code and examples:

```text
python_info/
├── playbooks/                          # Example playbooks (outside collection)
│   └── python_info.yml                # Demo playbook
├── collections/                        # Collection code
│   └── ansible_collections/
│       └── unixtools/
│           └── python_info/
│               ├── roles/
│               │   └── python_info/
│               │       ├── tasks/
│               │       │   └── main.yml
│               │       ├── meta/
│               │       │   └── main.yml
│               │       ├── molecule/
│               │       │   └── default/
│               │       │       ├── molecule.yml
│               │       │       ├── converge.yml
│               │       │       ├── prepare.yml
│               │       │       └── verify.yml
│               │       └── README.md
│               ├── galaxy.yml
│               └── README.md
├── requirements.yml
├── requirements.txt
└── PREREQUISITES.md
```

**Note**: Example playbooks are placed outside the collection for clarity and ease of development/testing.

#### Technical Design

##### 1. Python Discovery Strategy

The role will use multiple detection methods to ensure comprehensive Python discovery:

1. **PATH-based discovery**: Use `ansible.builtin.command` with `which -a python*` to find Python executables in PATH
2. **Common installation locations**: Check standard directories:
   - `/usr/bin/python*`
   - `/usr/local/bin/python*`
   - `/opt/python*/bin/python*`
   - `$HOME/.pyenv/versions/*/bin/python` (pyenv installations)
3. **Version verification**: Execute each found binary with `--version` to extract actual version
4. **Deduplication**: Remove duplicate entries based on canonical paths (following symlinks)

##### 2. Task Implementation

**Main tasks flow** (`tasks/main.yml`):

1. **Argument Validation** (no arguments expected, but validate empty spec for consistency)

   ```yaml
   - name: Validate role arguments
     ansible.builtin.validate_argument_spec:
       argument_spec: {}
   ```

2. **Find Python executables in PATH**

   ```yaml
   - name: Find Python executables in PATH
     ansible.builtin.shell: |
       which -a python python2 python3 2>/dev/null || true
     register: python_info_path_results
     changed_when: false
   ```

3. **Find Python in common directories**

   ```yaml
   - name: Find Python in standard locations
     ansible.builtin.find:
       paths:
         - /usr/bin
         - /usr/local/bin
       patterns: 'python*'
       file_type: file
       recurse: no
     register: python_info_standard_locations
   ```

4. **Find pyenv installations**

   ```yaml
   - name: Check for pyenv directory
     ansible.builtin.stat:
       path: "{{ ansible_env.HOME }}/.pyenv/versions"
     register: python_info_pyenv_dir
   
   - name: Find pyenv Python installations
     ansible.builtin.find:
       paths: "{{ ansible_env.HOME }}/.pyenv/versions"
       patterns: 'python'
       file_type: file
       recurse: yes
     when: python_info_pyenv_dir.stat.exists
     register: python_info_pyenv_results
   ```

5. **Combine and deduplicate paths**

   ```yaml
   - name: Combine all Python paths
     ansible.builtin.set_fact:
       python_info_all_paths: "{{ (python_info_path_list + python_info_standard_list + python_info_pyenv_list) | unique }}"
   ```

6. **Get version for each Python binary**

   ```yaml
   - name: Get Python version information
     ansible.builtin.command: "{{ python_info_item }} --version"
     loop: "{{ python_info_all_paths }}"
     loop_control:
       loop_var: python_info_item
     register: python_info_versions
     failed_when: false
     changed_when: false
   ```

7. **Resolve canonical paths and deduplicate**

   ```yaml
   - name: Get canonical paths
     ansible.builtin.stat:
       path: "{{ python_info_item.python_info_item }}"
     loop: "{{ python_info_versions.results }}"
     loop_control:
       loop_var: python_info_item
     register: python_info_canonical_paths
     when: python_info_item.rc == 0
   ```

8. **Build final result structure**

   ```yaml
   - name: Build Python information list
     ansible.builtin.set_fact:
       python_info_result: "{{ python_info_result | default([]) + [item_dict] }}"
     loop: "{{ python_info_canonical_paths.results }}"
     loop_control:
       loop_var: python_info_loop_item
     vars:
       item_dict:
         path: "{{ python_info_loop_item.stat.path }}"
         link_path: "{{ python_info_loop_item.python_info_item.python_info_item }}"
         version: "{{ python_info_loop_item.python_info_item.stdout | default(python_info_loop_item.python_info_item.stderr) }}"
     when: python_info_loop_item.python_info_item is defined
   ```

9. **Deduplicate by canonical path**

   ```yaml
   - name: Remove duplicates by canonical path
     ansible.builtin.set_fact:
       python_info_versions_list: "{{ python_info_result | unique(attribute='path') }}"
   ```

##### 3. Return Value

The role will set the following fact available to the playbook:

```yaml
python_info_versions_list: [
  {
    "path": "/usr/bin/python3.11",
    "link_path": "/usr/bin/python3",
    "version": "Python 3.11.2"
  },
  {
    "path": "/usr/bin/python3.9",
    "link_path": "/usr/bin/python3.9",
    "version": "Python 3.9.16"
  }
]
```

##### 4. Variables

All variables are prefixed with `python_info_`:

- `python_info_path_results` - Results from PATH search
- `python_info_standard_locations` - Results from standard directory search
- `python_info_pyenv_results` - Results from pyenv search
- `python_info_all_paths` - Combined list of all Python paths
- `python_info_versions` - Raw version output from each Python
- `python_info_canonical_paths` - Resolved canonical paths
- `python_info_result` - Intermediate result during building
- `python_info_versions_list` - **Final output fact** (the public API)

##### 5. Idempotency Consideration

As specified in requirements, this role is **NOT idempotent** - it will gather fresh information on every run. The role uses `changed_when: false` on information-gathering tasks to avoid incorrectly reporting changes, but the role itself always executes fully.

##### 6. Error Handling

- Use `failed_when: false` for Python binary execution to handle corrupted/incomplete installations
- Check for directory existence before searching (pyenv)
- Gracefully handle missing tools with `|| true` in shell commands
- Filter out failed results when building final list

#### Testing Strategy

##### Molecule Test Scenarios

1. **Default scenario** - System with multiple Python versions:
   - Verify all Python versions are discovered
   - Verify version strings are correctly parsed
   - Verify deduplication works (symlinks)

2. **Minimal scenario** - System with only one Python:
   - Verify single Python is found
   - Verify role doesn't fail when few Pythons exist

3. **pyenv scenario** - System with pyenv installations:
   - Verify pyenv Pythons are discovered
   - Verify system Pythons are also found

##### Verification Tasks

The `molecule/default/verify.yml` will check:

```yaml
- name: Verify Python info was collected
  ansible.builtin.assert:
    that:
      - python_info_versions_list is defined
      - python_info_versions_list | length > 0
      - python_info_versions_list[0].path is defined
      - python_info_versions_list[0].version is defined
```

#### Documentation Deliverables

1. **Role README.md** - Usage examples, return value documentation
2. **Collection README.md** - Collection overview and installation instructions
3. **Example playbook** - Demonstrating role usage

#### Dependencies

**requirements.yml**:

```yaml
collections:
  - name: ansible.posix
    version: ">=1.5.0"
```

**requirements.txt**:

```yaml
ansible>=2.14.0
ansible-lint>=6.0.0
molecule>=5.0.0
molecule-plugins[podman]>=23.0.0
```

#### References

- ANSIBLE_BP_v2.md: Variables (lines 38-68) - validate_argument_spec, variable prefixing, loop_control
- ANSIBLE_BP_v2.md: Code semantics (lines 99-110) - FQCN, avoid shell when possible, become
- ANSIBLE_BP_v2.md: Idempotency (lines 111-116) - Document non-idempotent operations
- ANSIBLE_BP_v2.md: Testing (lines 125-136) - Molecule testing requirements
- ANSIBLE_BP_v2.md: Documentation (lines 137-142) - README requirements
- ANSIBLE_DEV_RULES_v2.md: Testing guidelines (lines 112-121) - Molecule on OCI infrastructure

## Implementation notes

This chapter is owned by the Implementor. Product Owner exceptionally may insert slight changes.

### Phase 0 - Prerequisites

#### Implementation Status

**Status**: Completed

#### Deliverables Created

1. **PREREQUISITES.md** - Comprehensive prerequisite documentation with copy-paste commands
   - Location: `python_info/PREREQUISITES.md`
   - Includes setup instructions for: virtual environment, Ansible, collections, Python packages, development tools, Git configuration
   - Provides platform-specific commands for Linux/macOS/Windows
   - Contains verification commands and troubleshooting section

2. **requirements.yml** - Ansible collection dependencies
   - Location: `python_info/requirements.yml`
   - Specifies: `ansible.posix >= 1.5.0`

3. **requirements.txt** - Python package dependencies
   - Location: `python_info/requirements.txt`
   - Specifies: ansible>=2.14.0, ansible-lint>=6.0.0, molecule>=5.0.0, molecule-plugins[podman]>=23.0.0

4. **.gitignore** - Repository exclusions
   - Location: `.gitignore`
   - Excludes: .venv/, Python cache, Ansible temporary files, IDE files, OS files

#### Usage Instructions

To set up the development environment:

```bash
# 1. Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 2. Install Python dependencies
pip install -r python_info/requirements.txt

# 3. Install Ansible collection dependencies
ansible-galaxy collection install -r python_info/requirements.yml
```

#### Testing Verification

Prerequisites setup can be verified by following the checklist in PREREQUISITES.md:

```bash
# Verify virtual environment
echo $VIRTUAL_ENV

# Verify Ansible version
ansible --version

# Verify tools
ansible-lint --version
molecule --version
```

### Phase 1 - Core functionality

#### Implementation Status

**Status**: Completed

#### Structure Created

```text
python_info/collections/ansible_collections/unixtools/python_info/
├── galaxy.yml
├── README.md
├── playbooks/
│   └── example.yml
└── roles/
    └── python_info/
        ├── README.md
        ├── meta/
        │   └── main.yml
        ├── molecule/
        │   └── default/
        │       ├── converge.yml
        │       ├── molecule.yml
        │       ├── prepare.yml
        │       └── verify.yml
        └── tasks/
            └── main.yml
```

#### Implementation Details

**Role Location**: `collections/ansible_collections/unixtools/python_info/roles/python_info/`

**Main Tasks** (`tasks/main.yml`):

- Validates arguments (empty spec for consistency)
- Discovers Python executables via multiple methods:
  - PATH search using `which -a`
  - Standard directories (/usr/bin, /usr/local/bin)
  - pyenv installations (~/.pyenv/versions)
- Executes `--version` on each discovered binary
- Resolves canonical paths using `ansible.builtin.stat`
- Deduplicates by canonical path
- Returns `python_info_versions_list` fact

**Best Practices Compliance**:

- All variables prefixed with `python_info_`
- Custom loop variables (`python_info_item`, `python_info_loop_item`)
- FQCN used throughout (`ansible.builtin.*`)
- `changed_when: false` on information-gathering tasks
- `failed_when: false` for graceful error handling

**Molecule Tests** (`molecule/default/`):

- Uses Podman with Ubuntu 22.04 image
- `prepare.yml` installs Python for testing
- `converge.yml` runs the role
- `verify.yml` validates:
  - `python_info_versions_list` is defined and populated
  - Structure contains required fields (path, link_path, version)
  - No duplicate canonical paths
  - All paths are absolute

#### Testing Instructions

```bash
# Navigate to role directory
cd python_info/collections/ansible_collections/unixtools/python_info/roles/python_info

# Run complete test suite
molecule test

# Or run individual test steps:
molecule create    # Create test container
molecule converge  # Run the role
molecule verify    # Run verification tests
molecule destroy   # Clean up
```

#### Running the Example Playbook

```bash
# From project root
ansible-playbook python_info/playbooks/python_info.yml

# Output will show discovered Python versions
```

#### Linting

```bash
# From role directory
ansible-lint tasks/main.yml

# From collection directory
ansible-lint
```

#### Known Limitations

1. Requires `which` command on target system
2. Only detects Python in PATH, standard locations, and pyenv
3. Does not validate functional Python installations (only checks version)
4. Execution time depends on number of Python installations

#### Output Example

```yaml
python_info_versions_list:
  - path: "/usr/bin/python3.11"
    link_path: "/usr/bin/python3"
    version: "Python 3.11.2"
  - path: "/usr/bin/python3.9"
    link_path: "/usr/bin/python3.9"
    version: "Python 3.9.16"
```

#### Documentation

- Role README: `roles/python_info/README.md` - Usage examples, variables, output format
- Collection README: `README.md` - Installation, overview, development setup
- Example playbook: `../../../playbooks/python_info.yml` - Demonstration playbook (outside collection)

#### Next Steps for Users

1. Install the collection: `ansible-galaxy collection install -r requirements.yml`
2. Use in playbooks via `ansible.builtin.include_role` with name `unixtools.python_info.python_info`
3. Access results via `python_info_versions_list` fact

## Proposed changes

This chapter contains feedback from the Implementor. Use subchapter following the phase's name. The Product Owner, after accepting the feedback, moves proposals to the implementation plan. The Product Owner, after accepting the question, answers here or in the implementation plan. You can append to this chapter. Never edit already existing paragraphs.

## More information needed

This chapter contains clarification requests from the Implementor. Use subchapter following the phase's name. The Product Owner, after accepting the question, answers here or in the implementation plan. You can append to this chapter. Never edit already existing paragraphs.
