#!/data/data/com.termux/files/usr/bin/env python
'\nRender a web page to PDF with WeasyPrint. Passes the URL straight to weasyprint.HTML and writes the PDF; the entry point uses the fixed https://example.com demo values, so import :func:`convert_url_to_pdf` to convert another page.\n\nUsage:\n    python url2pdf.py\n\nExamples:\n    $ python url2pdf.py Runs as a script (python url2pdf.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to web_network_download/url2pdf.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/url2pdf.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
