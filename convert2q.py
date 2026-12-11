#!/data/data/com.termux/files/usr/bin/env python
'\nConvert declarative sentences found in text files into questions written to qmade.txt.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/convert2q.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/convert2q.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
