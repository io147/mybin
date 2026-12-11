#!/data/data/com.termux/files/usr/bin/env python
'Reflow long lines in Python module docstrings or plain text files.'
# Compatibility launcher: source relocated to python_dev_packaging/text-reformatter.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/text-reformatter.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
