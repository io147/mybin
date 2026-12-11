#!/data/data/com.termux/files/usr/bin/env python
'\nRender a setup.py from pyproject.toml for the detected build backend. Reads the PEP 621 metadata plus the backend-specific tables (flit, hatchling, maturin, meson, pdm, poetry, scikit-build, setuptools), normalises the dependencies, authors, README and license and writes a setup.py that reproduces the project without pyproject.toml.\n\nUsage:\n    new2old\n\nExamples:\n    $ new2old Runs as a script (python new2old.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/new2old.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/new2old.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
