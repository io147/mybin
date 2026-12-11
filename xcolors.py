#!/data/data/com.termux/files/usr/bin/env python
'Extract CSS hex colors (#RGB, #RGBA, #RRGGBB, #RRGGBBAA) from text files.'
# Compatibility launcher: source relocated to miscellaneous_review/xcolors.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/xcolors.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
