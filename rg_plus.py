#!/data/data/com.termux/files/usr/bin/env python
'ripgrep-like search across files, compressed archives, and removed Git files (Python 3.14+).'
# Compatibility launcher: source relocated to archive_compression/rg_plus.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/rg_plus.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
