#!/data/data/com.termux/files/usr/bin/env python
'Print a random cheatsheet from ~/.cheats, rendered as Markdown.\n\nPicks a random file from the ~/.cheats tree and renders it to the terminal with rich; exits with an error when the directory or its files are missing.\n'
# Compatibility launcher: source relocated to documents_pdf/rcht.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/rcht.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
