#!/data/data/com.termux/files/usr/bin/env python
'Remove Requires-Dist entries from METADATA of all installed distributions.'
# Compatibility launcher: source relocated to miscellaneous_review/rm_dep.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/rm_dep.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
