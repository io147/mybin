#!/data/data/com.termux/files/usr/bin/env python
# Compatibility launcher: source relocated to documents_pdf/html2pdf.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/html2pdf.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
