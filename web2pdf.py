#!/data/data/com.termux/files/usr/bin/env python
'\nConvert web pages or local HTML files to PDF (WeasyPrint backend).\n\n'
# Compatibility launcher: source relocated to web_network_download/web2pdf.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/web2pdf.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
