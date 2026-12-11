#!/data/data/com.termux/files/usr/bin/env python
'\nConvert .zip archives to .tar.xz, preserving metadata and verifying the result.\n\n'
# Compatibility launcher: source relocated to archive_compression/zip2xz.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/zip2xz.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
