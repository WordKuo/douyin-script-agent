#!/usr/bin/env python3
"""
Python Package Manager Setup for Claude Code

Configure Python package management preferences for this project.
"""

import argparse
import json
import os
import sys
from pathlib import Path

# Configuration paths
PROJECT_CONFIG = Path(".claude/package-manager.json")
GLOBAL_CONFIG = Path.home() / ".claude" / "package-manager.json"

def detect_python_package_manager():
    """Detect current Python package manager setup"""
    detection = {
        "pythonFound": False,
        "virtualEnv": None,
        "requirementsFile": None,
        "pyprojectToml": False,
        "condaEnv": False,
        "activeEnv": None
    }

    # Check if we're in a virtual environment
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        detection["pythonFound"] = True
        detection["virtualEnv"] = "activated"
        detection["activeEnv"] = "venv"

    # Check for virtual environment directory
    venv_path = Path(".venv")
    if venv_path.exists():
        detection["pythonFound"] = True
        detection["virtualEnv"] = "directory"

    # Check for requirements.txt
    if Path("requirements.txt").exists():
        detection["requirementsFile"] = "requirements.txt"

    # Check for pyproject.toml
    if Path("pyproject.toml").exists():
        detection["pyprojectToml"] = True

    # Check for conda environment
    if "CONDA_DEFAULT_ENV" in os.environ:
        detection["condaEnv"] = True
        detection["pythonFound"] = True

    return detection

def set_python_package_manager(manager, is_global=False):
    """Set Python package manager preference"""
    config_path = GLOBAL_CONFIG if is_global else PROJECT_CONFIG
    config_path.parent.mkdir(parents=True, exist_ok=True)

    config = {}
    if config_path.exists():
        with open(config_path, 'r') as f:
            config = json.load(f)

    # Update Python package manager config
    config["pythonPackageManager"] = manager

    if is_global:
        config["defaultForPython"] = True
    else:
        if "defaultForPython" in config:
            del config["defaultForPython"]

    with open(config_path, 'w') as f:
        json.dump(config, f, indent=2)

    print(f"✅ Python package manager set to '{manager}' in {config_path}")

def list_python_package_managers():
    """List available Python package managers"""
    managers = [
        ("pip", "Standard Python package manager"),
        ("pipenv", "Pipenv for dependency management"),
        ("poetry", "Poetry for Python project management"),
        ("conda", "Conda for cross-platform package management")
    ]

    print("\nAvailable Python package managers:")
    for manager, desc in managers:
        print(f"  {manager:<8} - {desc}")

def main():
    parser = argparse.ArgumentParser(description="Setup Python package manager for Claude Code")
    parser.add_argument("--detect", action="store_true", help="Detect current Python package manager setup")
    parser.add_argument("--global", action="store_true", help="Set global preference")
    parser.add_argument("--project", choices=["pip", "pipenv", "poetry", "conda"], help="Set project preference")
    parser.add_argument("--list", action="store_true", help="List available Python package managers")

    args = parser.parse_args()

    if args.detect:
        detection = detect_python_package_manager()
        print("\nPython Package Manager Detection:")
        print(f"Python found: {detection['pythonFound']}")
        print(f"Virtual environment: {detection['virtualEnv']}")
        print(f"Requirements file: {detection['requirementsFile']}")
        print(f"pyproject.toml: {detection['pyprojectToml']}")
        print(f"Conda environment: {detection['condaEnv']}")
        print(f"Active environment: {detection['activeEnv']}")

        if detection['pythonFound']:
            print("\n🐍 Python project detected!")
            if detection['virtualEnv']:
                print("💼 Virtual environment is active/available")
            if detection['requirementsFile']:
                print("📋 requirements.txt found")
        else:
            print("\n❌ No Python project detected")

    elif args.project:
        if args.global:
            set_python_package_manager(args.project, True)
        else:
            set_python_package_manager(args.project, False)

    elif args.list:
        list_python_package_managers()

    else:
        parser.print_help()

if __name__ == "__main__":
    main()