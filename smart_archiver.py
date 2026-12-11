#!/data/data/com.termux/files/usr/bin/env python
'\nArchive files by automatically choosing the best compression algorithm.\n\n'
# Compatibility launcher: source relocated to archive_compression/smart_archiver.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/smart_archiver.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
