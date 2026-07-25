# Cyberdeck System Status Module

A deliberately small reference implementation for Cyberdeck Module API v1. It adds a native
`SYSTEM STATUS // 診断` workspace that displays local runtime diagnostics and demonstrates module
metadata, scoped storage paths, notifications, prompt handling, and a `/status` command.

Modules are trusted Python code and run inside Cyberdeck with your user permissions. Review a
module before installing it.

## Install

Cyberdeck 0.2 or newer is required. Install directly from GitHub:

```bash
cyberdeck module install git+https://github.com/jessecanderson/cyberdeck-module-system-status.git
```

Then launch Cyberdeck and use `/module system-status` or `Ctrl+M` to open it. New installs mount
without restarting Cyberdeck.

## Develop

```bash
git clone https://github.com/jessecanderson/cyberdeck-module-system-status.git
cd cyberdeck-module-system-status
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
cyberdeck module link .
ruff check .
pytest
python -m build
python -m twine check dist/*
```

See the [Cyberdeck Module API v1 documentation](https://github.com/jessecanderson/cyberdeck/blob/main/docs/modules.md)
for the complete contract and lifecycle behavior.
