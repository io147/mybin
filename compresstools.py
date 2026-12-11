#!/data/data/com.termux/files/usr/bin/env python
'\nCompress or decompress files and folders with seven codecs. Picks the algorithm with the flags (-z zstd, -x xz, -7 7z, -g gzip, -b bz2, -r brotli, -l lz4), compresses the single files in memory or in chunks and the folders asynchronously, and -d decompresses the archives again.\n\nUsage:\n    compresstools [-z|-x|-7|-g|-b|-r|-l] [-d] [paths ...]\n\nOptions:\n    -z, --zstd Use Zstandard compression -x, --xz Use XZ/LZMA compression -7, --7z Use 7-Zip compression -g, --gzip Use Gzip compression -b, --bz2 Use Bzip2 compression -r, --brotli Use Brotli compression -l, --lz4 Use LZ4 compression -d, --decompress Decompress files\n\nExamples:\n    $ compresstools -z big.log $ compresstools -x -d big.log.xz\n\nCommand-line script:\n    run python compresstools.py or the compresstools command.\n\n'
# Compatibility launcher: source relocated to archive_compression/compresstools.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/compresstools.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
