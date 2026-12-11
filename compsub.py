#!/data/data/com.termux/files/usr/bin/env python
'\nCompress the subdirectories of the current folder into tar.zst, tar.br or tar.xz. Packs each directory with tar plus zstd (level 19), brotli (quality 11) or lzma, and -d safely extracts the archives again with a path-traversal guard; the algorithm, level and recursion depth are configurable.\n\nUsage:\n    compsub {-c|-d} {-z|-b|-x} [paths ...] [--level N]\n\nPositional arguments:\n    paths ... Files/dirs to process (default: .)\n\nOptions:\n    -c, --compress Compress directories to archives -d, --decompress Decompress archives back to directories -z, --zstd -b, --brotli -x, --lzma --level Override compression level/quality for the selected algorithm --no-recursive Disable recursive scan for inputs\n\nExamples:\n    $ compsub -c -z . $ compsub -d -z dist/\n\nCommand-line script:\n    run python compsub.py or the compsub command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/compsub.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/compsub.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
