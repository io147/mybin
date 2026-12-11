#!/data/data/com.termux/files/usr/bin/env python
'\nCompare two files and show their differences in a textual TUI.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/tdif.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/tdif.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
