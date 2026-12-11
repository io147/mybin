#!/data/data/com.termux/files/usr/bin/env python
'Detect and fix Python 2 print statements.\n\nWalks a file or directory tree, tokenizes each source with tokenize and rewrites print statements to print() calls; a flag enables automatic in-place fixing.\n'
# Compatibility launcher: source relocated to miscellaneous_review/oldpi.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/oldpi.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
