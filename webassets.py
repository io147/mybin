#!/data/data/com.termux/files/usr/bin/env python
'\nUnified web-asset minifier and Meson JSON-doc validator.\n\n'
# Compatibility launcher: source relocated to web_network_download/webassets.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/webassets.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
