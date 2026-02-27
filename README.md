# Python Starter Template

A minimal Python project scaffold with modern tooling. Used as an example template in [ContextBus](https://bus.datalabio.xyz).

## Features
- Python 3.11+ with `pyproject.toml` (PEP 621)
- `src/` layout for clean imports
- Pytest configured with coverage
- Ruff for linting and formatting
- GitHub Actions CI pipeline
- Pre-configured `.gitignore`

## Quick Start

```bash
# Clone this template
gh repo create my-project --template furmanlukasz/python-starter-template

# Install dependencies
cd my-project
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

# Run tests
pytest

# Lint and format
ruff check src/ tests/
ruff format src/ tests/
```

## Project Structure

```
python-starter-template/
  src/
    starter/
      __init__.py      # Package init with version
      main.py          # Entry point
      utils.py         # Utility functions
  tests/
    test_main.py       # Example tests
  pyproject.toml       # Project metadata and dependencies
  .github/
    workflows/
      ci.yml           # GitHub Actions CI
  .gitignore
  README.md
```

## Customization

1. Rename `src/starter/` to your package name
2. Update `pyproject.toml` with your project details
3. Add dependencies to `[project.dependencies]`
4. Write your code in `src/yourpackage/`

## License

MIT
