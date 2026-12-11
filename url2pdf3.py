#!/data/data/com.termux/files/usr/bin/env python
'\nSave a web page as PDF with pdfkit, reporting the errors. Normalises the URL, names the output after the sanitised domain, converts it with pdfkit and returns a non-zero exit status when the conversion fails.\n\nUsage:\n    url2pdf3 URL\n\nExamples:\n    $ url2pdf3 example.com Runs as a script (python url2pdf3.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to web_network_download/url2pdf3.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/url2pdf3.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
