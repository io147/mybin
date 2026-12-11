#!/data/data/com.termux/files/usr/bin/env python
'\nCompress or decompress entries in the current directory using 7-Zip modes. The basic, named, and full subcommands can remove inputs after processing.\n\n'
# Compatibility launcher: source relocated to archive_compression/7ziper.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/7ziper.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
