#!/data/data/com.termux/files/usr/bin/env python
'\nRender Markdown or text (file, URL, stdin) in the terminal with rich and a pager.\n\n'
# Compatibility launcher: source relocated to web_network_download/plow.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/plow.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
