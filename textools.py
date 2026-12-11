#!/data/data/com.termux/files/usr/bin/env python
'\nText kit: count words and characters in text files in parallel.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/textools.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/textools.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
