#!/data/data/com.termux/files/usr/bin/env python
'\nUnified multi-codec compression toolkit.\n\n'
# Compatibility launcher: source relocated to archive_compression/xcompress.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/xcompress.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
