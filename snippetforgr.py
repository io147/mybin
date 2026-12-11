#!/data/data/com.termux/files/usr/bin/env python
'\nUnified code-snippet extractor for Markdown, HTML and other text files.\n\n'
# Compatibility launcher: source relocated to documents_pdf/snippetforgr.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/snippetforgr.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
