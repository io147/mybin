#!/data/data/com.termux/files/usr/bin/env python
'\nSort .whl files in a directory into `installed/` and `not_installed/`. A wheel is considered "installed" if a package with the same (canonical) name is present in the current Python environment, regardless of version.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/folderize_wheels.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/folderize_wheels.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
