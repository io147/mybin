#!/data/data/com.termux/files/usr/bin/env python
'\nCompress the files above 500 KB below the current directory. Streams each large file through xz (or the -b algorithm: gz, bz2, br, zst, lz4, 7z) in 1 MB chunks and replaces it with the archive; -d decompresses the recognised archives and --list/--show-reduction only the report the candidates.\n\nUsage:\n    compress_files_500k [-b ALGO] [-d] [--list] [--show-reduction]\n\nOptions:\n    -b Compression algorithm (default: xz) -d Decompress supported archive files instead of compressing --list Print matching filenames without compressing or deleting files --show-reduction With --list, test-compress files and show their size reduction\n\nExamples:\n    $ compress_files_500k -b zst --show-reduction\n\nCommand-line script:\n    run python compress_files_500k.py or the compress_files_500k command.\n\n'
# Compatibility launcher: source relocated to archive_compression/compress_files_500k.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/compress_files_500k.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
