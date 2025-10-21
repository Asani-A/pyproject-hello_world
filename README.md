# Project 0 - Professional Hello World

A comprehensive Python project demonstrating professional development practices, testing, documentation, and tooling.

## 🚀 Features

- Command-line interface with argparse
- Comprehensive testing with pytest (unit tests) and behave (acceptance tests)
- Code quality with flake8, black, isort, and mypy
- Documentation with Sphinx and ReadTheDocs theme
- Automated testing with tox
- Type hints throughout the codebase
- Logging with configurable verbosity

## 🛠️ Tech Stack

- Python 3.11
- pytest + pytest-cov
- behave (BDD)
- Sphinx
- flake8, black, isort, mypy
- tox

## 📁 Project Structure
project_0/
├── src/hello_world.py # Main application
├── tests/ # Test suites
├── docs/ # Documentation
├── pyproject.toml # Project configuration
├── tox.ini # Test automation
└── README.md


## Quick Start

```bash
# Create environment
conda create -n project_0 python=3.11
conda activate project_0

# Install dependencies
conda install --file requirements-dev.txt --channel=conda-forge

# Run tests
tox

# Run application
python src/hello_world.py --who "World"
