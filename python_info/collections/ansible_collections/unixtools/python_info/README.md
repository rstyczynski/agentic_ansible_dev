# Ansible Collection - unixtools.python_info

Collection for gathering Python installation information on Unix-like systems.

## Description

This collection provides tools to discover and report on Python installations across your infrastructure. It's particularly useful for:

- Pre-flight checks before deploying Python applications
- Auditing Python versions across your infrastructure
- Verifying Python availability for Ansible itself
- Identifying outdated or multiple Python installations

## Included Content

### Roles

- `python_info` - Discovers and returns information about all Python installations

## Installation

### From Ansible Galaxy

```bash
ansible-galaxy collection install unixtools.python_info
```

### From Source

```bash
# Clone the repository
git clone https://github.com/example/unixtools-python_info.git

# Build the collection
ansible-galaxy collection build

# Install the collection
ansible-galaxy collection install unixtools-python_info-*.tar.gz
```

### Using requirements.yml

Create a `requirements.yml` file:

```yaml
---
collections:
  - name: unixtools.python_info
    version: ">=1.0.0"
```

Install with:

```bash
ansible-galaxy collection install -r requirements.yml
```

## Usage

### Basic Example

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

### Check Python Version Requirements

```yaml
---
- name: Verify Python 3.9+ is available
  hosts: servers
  tasks:
    - name: Get Python info
      ansible.builtin.include_role:
        name: unixtools.python_info.python_info

    - name: Verify Python 3.9+
      ansible.builtin.assert:
        that:
          - python_info_versions_list | selectattr('version', 'search', 'Python 3\\.([9-9]|[1-9][0-9])') | list | length > 0
        fail_msg: "Python 3.9 or higher is required but not found"
```

### Run Example Playbook

An example playbook is included in the collection:

```bash
ansible-playbook unixtools.python_info.example
```

Or run it directly:

```bash
ansible-playbook collections/ansible_collections/unixtools/python_info/playbooks/example.yml
```

## Requirements

- Ansible 2.14 or higher
- Target systems: Unix-like OS (Linux, macOS, BSD)
- `which` command available on target systems

## Dependencies

This collection has minimal dependencies:

```yaml
collections:
  - name: ansible.posix
    version: ">=1.5.0"
```

## Testing

The collection is tested using Molecule with Podman containers.

### Prerequisites

```bash
# Install testing dependencies
pip install molecule molecule-plugins[podman] ansible-lint
```

### Running Tests

```bash
# Navigate to the role directory
cd collections/ansible_collections/unixtools/python_info/roles/python_info

# Run all tests
molecule test

# Run individual steps
molecule create
molecule converge
molecule verify
molecule destroy
```

## Output Format

The `python_info` role sets the `python_info_versions_list` fact:

```yaml
python_info_versions_list:
  - path: "/usr/bin/python3.11"
    link_path: "/usr/bin/python3"
    version: "Python 3.11.2"
  - path: "/usr/bin/python3.9"
    link_path: "/usr/bin/python3.9"
    version: "Python 3.9.16"
```

### Fields

- `path` - Canonical path to the Python binary (following symlinks)
- `link_path` - Path used to discover the binary (may be a symlink)
- `version` - Version string from `python --version`

## Development

### Setting Up Development Environment

See [PREREQUISITES.md](../../PREREQUISITES.md) for detailed setup instructions.

Quick start:

```bash
# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
ansible-galaxy collection install -r requirements.yml

# Run linter
ansible-lint

# Run tests
molecule test
```

### Code Quality

All code is checked with:

- `ansible-lint` - Ansible best practices
- `yamllint` - YAML formatting
- Molecule tests - Functional testing

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests: `molecule test`
5. Run linter: `ansible-lint`
6. Submit a pull request

## License

MIT

## Author Information

This collection is maintained by the Ansible community.

## Support

- Documentation: https://github.com/example/unixtools-python_info
- Issues: https://github.com/example/unixtools-python_info/issues

## Changelog

### v1.0.0

- Initial release
- `python_info` role for discovering Python installations
- Molecule test scenarios
- Example playbook

