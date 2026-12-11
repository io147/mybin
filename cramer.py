#!/data/data/com.termux/files/usr/bin/env python
"\nCompress or decompress files with snappy, lz4 or gzip through cramjam. Takes a file or a folder, compresses every match (or decompresses the .sz/.lz4/.gz files again) with the chosen algorithm, guessing the algorithm from the extension when decompressing. --keep preserves the originals and --skip-existing avoids overwriting earlier output.\n\nUsage:\n    cramer PATH [--compress|--decompress] [--algo snappy|lz4|gzip]\n\nPositional arguments:\n    path File or folder to process\n\nOptions:\n    -c, --compress Compress files (default) -d, --decompress Decompress files -a, --algo -k, --keep Keep the original files --dry-run Show what would happen, don't write or delete --skip-existing Skip files whose output already exists\n\nExamples:\n    $ cramer data/ --algo lz4 $ cramer data/ --decompress\n\nCommand-line script:\n    run python cramer.py or the cramer command.\n\n"
# Compatibility launcher: source relocated to archive_compression/cramer.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/cramer.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
