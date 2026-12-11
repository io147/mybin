#!/data/data/com.termux/files/usr/bin/env python
# Compatibility launcher: source relocated to python_dev_packaging/pyproject2setup.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/pyproject2setup.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
