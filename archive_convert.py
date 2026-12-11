#!/data/data/com.termux/files/usr/bin/env python
'\nConvert tar/zip archives to .tar.br and back. Repacks the tar, zip, tgz, txz, zst and 7z archives as Brotli-compressed tars (quality 11, or 3 above 10 MB, streamed in 1 MB chunks) with eight parallel jobs, and -d decompresses the .tar.br files again.\n\nUsage:\n    archive_convert [paths ...] [-d]\n\nPositional arguments:\n    paths ... Files or directories to process (default: current directory).\n\nOptions:\n    -d, --decompress Decompress the given .tar.br file(s) back to .tar.\n\nExamples:\n    $ archive_convert dist/ $ archive_convert bundle.tar.br -d\n\nCommand-line script:\n    run python archive_convert.py or the archive_convert command.\n\n'
# Compatibility launcher: source relocated to archive_compression/archive_convert.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/archive_convert.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
