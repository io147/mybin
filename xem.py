#!/data/data/com.termux/files/usr/bin/env python
'\nExtract the data: URIs of HTML files into extracted_base64. Finds the base64 data URLs, decodes them, names the files after a content hash with the extension inferred from the MIME type and writes them to extracted_base64, skipping the duplicates.\n\nUsage:\n    xem [html files ...]\n\nExamples:\n    $ xem page.html Runs as a script (python xem.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to web_network_download/xem.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/xem.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
