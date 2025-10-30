# Ansible Role: python_info

Discovers and returns information about all Python installations on a Unix-like system.

## Description

This role scans the target system for Python installations and returns a structured list containing:
- Canonical path to Python binary
- Link path (if accessed via symlink)
- Python version string

The role searches multiple locations:
- Executables in PATH (python, python2, python3)
- Standard installation directories (/usr/bin, /usr/local/bin)
- pyenv installations (~/.pyenv/versions/)

## Requirements

- Ansible 2.14 or higher
- Target system: Unix-like OS (Linux, macOS, BSD)

## Role Variables

This role takes no input variables.

### Output Variables

The role sets the following fact:

- `python_info_versions_list`: List of dictionaries containing Python installation information

Each item in the list contains:
- `path`: Canonical path to the Python binary
- `link_path`: Path used to access the binary (may be a symlink)
- `version`: Version string from `python --version`

## Dependencies

None.

## Example Playbook

### Basic Usage

```yaml
---
- name: Gather Python information
  hosts: all
  tasks:
    - name: Include python_info role
      ansible.builtin.include_role:
        name: unixtools.python_info.python_info

    - name: Display Python versions
      ansible.builtin.debug:
        var: python_info_versions_list
```

### Using the Results

```yaml
---
- name: Check Python availability
  hosts: servers
  tasks:
    - name: Get Python info
      ansible.builtin.include_role:
        name: unixtools.python_info.python_info

    - name: Check for Python 3.9+
      ansible.builtin.assert:
        that:
          - python_info_versions_list | selectattr('version', 'search', 'Python 3\\.([9-9]|[1-9][0-9])') | list | length > 0
        fail_msg: "Python 3.9 or higher is required"
        success_msg: "Python 3.9+ is available"

    - name: Display all Python versions
      ansible.builtin.debug:
        msg: "Found Python at {{ item.path }} ({{ item.version }})"
      loop: "{{ python_info_versions_list }}"
      loop_control:
        label: "{{ item.version }}"
```

### Conditional Tasks Based on Python Version

```yaml
---
- name: Configure based on Python version
  hosts: all
  tasks:
    - name: Get Python info
      ansible.builtin.include_role:
        name: unixtools.python_info.python_info

    - name: Set Python 3 path
      ansible.builtin.set_fact:
        python3_path: "{{ (python_info_versions_list | selectattr('version', 'search', 'Python 3') | first).path }}"
      when: python_info_versions_list | selectattr('version', 'search', 'Python 3') | list | length > 0

    - name: Install packages with Python 3
      ansible.builtin.pip:
        name: requests
        executable: "{{ python3_path }}"
      when: python3_path is defined
```

## Example Output

```yaml
python_info_versions_list:
  - path: "/usr/bin/python3.11"
    link_path: "/usr/bin/python3"
    version: "Python 3.11.2"
  - path: "/usr/bin/python3.9"
    link_path: "/usr/bin/python3.9"
    version: "Python 3.9.16"
  - path: "/usr/bin/python2.7"
    link_path: "/usr/bin/python2"
    version: "Python 2.7.18"
  - path: "/home/user/.pyenv/versions/3.10.8/bin/python"
    link_path: "/home/user/.pyenv/versions/3.10.8/bin/python"
    version: "Python 3.10.8"
```

## Idempotency

This role is **not idempotent** by design. It gathers fresh information on every execution. However, it uses `changed_when: false` on information-gathering tasks to avoid incorrectly reporting changes to the system state.

## Performance

The role executes `python --version` for each discovered Python binary. On systems with many Python installations, this may take a few seconds. The role is optimized by:
- Deduplicating paths before version checks
- Using parallel loops where possible
- Failing gracefully on broken installations

## Limitations

- Only detects Python binaries that are executable by the Ansible user
- Requires `which` command on the target system
- Does not detect Python installations in non-standard locations unless they're in PATH
- Does not validate that detected binaries are fully functional Python installations

## Testing

This role is tested using Molecule with Docker. See the `molecule/` directory for test scenarios.

To run tests:

```bash
molecule test
```

## License

MIT

## Author Information

This role was created for the unixtools collection.

