#!/data/data/com.termux/files/usr/bin/env python
'\nScaffold a new Python project with linting, tests and CI. Creates the package layout, pyproject.toml, .gitignore, a pre-commit configuration (ruff, black, isort, mypy, the standard hooks), a pytest test and a GitHub Actions workflow, then installs the development requirements and initialises the virtual environment. The project directory can be passed as the first argument, otherwise the prompts ask for it.\n\nUsage:\n    py_dev [PROJECT_NAME]\n\nExamples:\n    $ py_dev mylib Runs as a script (python py_dev.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/py_dev.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/py_dev.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
