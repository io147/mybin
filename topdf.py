#!/data/data/com.termux/files/usr/bin/env python
'\nUnified document-to-PDF converter (HTML, Markdown, CHM, SVG, dictionaries).\n\n'
# Compatibility launcher: source relocated to documents_pdf/topdf.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/topdf.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
