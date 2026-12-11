#!/data/data/com.termux/files/usr/bin/env python
'\nDelete the Requires-Dist lines from package metadata and archives. Processes METADATA/PKG-INFO/PKGINFO files and the same files inside wheels, zips and tarballs (including brotli/zstd/lz4/lzma compressed archives), removing the dependency declarations and logging every removed line to /sdcard/reqz.txt.\n\nUsage:\n    noreq\n\nExamples:\n    $ noreq Destructive: it strips dependency metadata from the packages in the current tree.\n\n'
# Compatibility launcher: source relocated to archive_compression/noreq.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/noreq.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
