#!/data/data/com.termux/files/usr/bin/env python
'\nExtract URLs from a remote web page and save unique ones to urls.txt.\n\nUsage:\n    python script.py https://example.com/page\n\n'
# Compatibility launcher: source relocated to web_network_download/xlinks.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/xlinks.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
