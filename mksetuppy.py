#!/data/data/com.termux/files/usr/bin/env python
"\nGenerate a setup.py from the project's pyproject.toml. Detects the build backend (setuptools, poetry, flit, hatchling ...), reads the PEP 621 metadata (with TOML fallbacks), discovers packages and package data and writes a setup.py that reproduces that metadata for tools that still need one.\n\nUsage:\n    mksetuppy\n\nExamples:\n    $ mksetuppy Runs as a script (python mksetuppy.py) in the directory it should act on; the module can also be imported.\n\n"
# Compatibility launcher: source relocated to python_dev_packaging/mksetuppy.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/mksetuppy.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
