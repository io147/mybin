#!/data/data/com.termux/files/usr/bin/env python
'\nDownload a package from PyPI.\n\n'
# Compatibility launcher: source relocated to web_network_download/spdown.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/spdown.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
