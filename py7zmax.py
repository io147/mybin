#!/data/data/com.termux/files/usr/bin/env python
'\nCompress a single file into a .7z archive with maximum LZMA2 settings. Writes <name>.7z with the LZMA2 filter at preset 9 plus the extreme flag, replaces the file atomically and removes the original once the archive is complete. Existing archives are never overwritten.\n\nUsage:\n    py7zmax FILE\n\nExamples:\n    $ py7zmax dump.sql Runs as a script (python py7zmax.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to archive_compression/py7zmax.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/py7zmax.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
