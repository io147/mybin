#!/data/data/com.termux/files/usr/bin/env python
'\nInspect and validate .whl files.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/wheel_inspector.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/wheel_inspector.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
