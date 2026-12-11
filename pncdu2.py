#!/data/data/com.termux/files/usr/bin/env python
# Compatibility launcher: source relocated to miscellaneous_review/pncdu2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/pncdu2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
