#!/data/data/com.termux/files/usr/bin/env python
'\nRecursively extract embedded base64 data-URIs from files.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/xembed.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/xembed.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
