#!/data/data/com.termux/files/usr/bin/env python
'Extract fenced code blocks from Markdown files or package METADATA files.'
# Compatibility launcher: source relocated to python_dev_packaging/codeharvest.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/codeharvest.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
