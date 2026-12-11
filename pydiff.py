#!/data/data/com.termux/files/usr/bin/env python
'Compare two Python files: shared/unique functions, classes, constants, and lines.'
# Compatibility launcher: source relocated to miscellaneous_review/pydiff.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/pydiff.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
