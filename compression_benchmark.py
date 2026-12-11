#!/data/data/com.termux/files/usr/bin/env python
'\nCompare every available compression codec on one file or folder. Runs gzip, bz2, xz, zip, brotli, zstandard, lz4, 7z, lzma, snappy, zopfli, PPMd and deflate64 at several levels (each codec only when its package is installed), prints size/ratio/time for every combination, then copies the smallest result next to the input.\n\nUsage:\n    compression_benchmark FILE_OR_FOLDER\n\nExamples:\n    $ compression_benchmark dump.sql Runs as a script (python compression_benchmark.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to archive_compression/compression_benchmark.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/compression_benchmark.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
