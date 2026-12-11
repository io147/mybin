#!/data/data/com.termux/files/usr/bin/env python
'\nUnified text splitting and merging toolkit.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/spl.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/spl.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
