#!/data/data/com.termux/files/usr/bin/env python
'\nSave a web page as PDF with pdfkit, named after the site. Takes the URL on the command line, derives a safe file name from the host (www. removed) and writes <host>.pdf through pdfkit.from_url.\n\nUsage:\n    url2pdf2 URL\n\nExamples:\n    $ url2pdf2 https://example.com/docs Runs as a script (python url2pdf2.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to web_network_download/url2pdf2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/url2pdf2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
