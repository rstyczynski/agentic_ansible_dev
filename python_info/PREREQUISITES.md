# Prerequisites for python_info Ansible Role

This document provides step-by-step commands to set up your development environment for the `python_info` Ansible role.

## Python Virtual Environment Setup

### Purpose

Create an isolated Python environment for Ansible development following best practices.

### Commands

```bash
# Create virtual environment in project directory
python3 -m venv .venv

# Activate (Linux/macOS)
source .venv/bin/activate

# Activate (Windows - PowerShell)
.venv\Scripts\Activate.ps1

# Activate (Windows - CMD)
.venv\Scripts\activate.bat
```

### Verification

```bash
# Verify Python is using virtual environment
python --version
which python  # Linux/macOS
where python  # Windows

# You should see path pointing to .venv directory
```

### Troubleshooting

- If `python3` is not found, try `python` or install Python 3.8+
- On Windows, you may need to enable script execution: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

## Ansible Installation

### Purpose

Install Ansible in the virtual environment to ensure version compatibility.

### Commands

```bash
# Make sure virtual environment is activated (see above)
# Install Ansible
pip install ansible>=2.14.0

# Upgrade pip if needed
pip install --upgrade pip
```

### Verification

```bash
# Verify Ansible installation
ansible --version

# Should show Ansible 2.14.0 or higher
```

## Collection Dependencies

### Purpose

Install required Ansible collections specified in `requirements.yml`.

### Commands

```bash
# Install collections from requirements.yml
ansible-galaxy collection install -r requirements.yml

# To upgrade existing collections
ansible-galaxy collection install -r requirements.yml --force
```

### Verification

```bash
# List installed collections
ansible-galaxy collection list

# Should show ansible.posix and other dependencies
```

### Troubleshooting

- If installation fails, ensure you have internet connectivity
- Check that `requirements.yml` is in the current directory
- Try with `--verbose` flag for detailed error messages

## Python Dependencies

### Purpose

Install Python packages required for development, testing, and linting.

### Commands

```bash
# Install Python dependencies from requirements.txt
pip install -r requirements.txt

# To upgrade packages
pip install -r requirements.txt --upgrade
```

### Verification

```bash
# Verify installations
ansible-lint --version
molecule --version

# List all installed packages
pip list
```

## Development Tools

### Purpose

Configure tools for code quality and testing.

### ansible-lint Configuration

```bash
# Run ansible-lint on your playbooks/roles
ansible-lint

# Run with specific rules
ansible-lint --profile production
```

### Molecule Configuration

```bash
# Verify Molecule installation
molecule --version

# List available Molecule drivers
molecule drivers
```

### Podman Setup (for Molecule testing)

Molecule uses Podman for testing. Ensure Podman is installed:

```bash
# Verify Podman installation
podman --version
podman ps

# If Podman is not installed:
# - Linux (RHEL/Fedora): sudo dnf install podman
# - Linux (Debian/Ubuntu): sudo apt-get install podman
# - macOS: brew install podman && podman machine init && podman machine start
# - Windows: Follow https://podman.io/getting-started/installation
```

## Git Configuration

### Purpose

Configure Git to ignore virtual environment and other generated files.

### Commands

```bash
# Verify .gitignore is in place
cat .gitignore

# Should contain .venv and other exclusions
```

### Verification

```bash
# Check git status - .venv should not appear
git status

# Verify .venv is ignored
git check-ignore .venv
# Should output: .venv
```

## Environment Verification Checklist

Run these commands to verify your complete setup:

```bash
# 1. Virtual environment is activated
echo $VIRTUAL_ENV  # Should show path to .venv

# 2. Python version
python --version  # Should be 3.8+

# 3. Ansible version
ansible --version  # Should be 2.14.0+

# 4. ansible-lint
ansible-lint --version

# 5. Molecule
molecule --version

# 6. Podman (for testing)
podman --version

# 7. Collections installed
ansible-galaxy collection list | grep ansible.posix

# 8. Git repository clean
git status
```

## Next Steps

Once all prerequisites are met:

1. Navigate to the collection directory
2. Run tests with `molecule test`
3. Use the role in your playbooks

## Common Issues

### Issue: "ansible-galaxy: command not found"

**Solution**: Ensure virtual environment is activated and Ansible is installed

```bash
source .venv/bin/activate
pip install ansible
```

### Issue: Molecule fails to start Podman containers

**Solution**: Ensure Podman service is running

```bash
# On macOS: Ensure Podman machine is started
podman machine start

# On Linux: Ensure Podman socket is available
systemctl --user start podman.socket

# Check Podman status
podman info
```

### Issue: Permission denied when activating virtual environment

**Solution**: Ensure execute permissions are set

```bash
chmod +x .venv/bin/activate
```

### Issue: Collection installation fails

**Solution**: Check internet connection and try with verbose output

```bash
ansible-galaxy collection install -r requirements.yml --verbose
```

## Support

For additional help:

- Ansible Documentation: https://docs.ansible.com/
- Molecule Documentation: https://molecule.readthedocs.io/
- ansible-lint: https://ansible-lint.readthedocs.io/

