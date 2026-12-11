#!/data/data/com.termux/files/usr/bin/env python
'\nDelete a member from a .tar.zst archive. Streams the archive through zstandard into a temporary tar, drops the requested member, and replaces the original archive with the rebuilt one without disturbing the other entries.\n\nUsage:\n    rm_from_archive ARCHIVE.tar.zst MEMBER\n\nExamples:\n    $ rm_from_archive pkg.tar.zst pkg/tests.py Runs as a script (python rm_from_archive.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to archive_compression/rm_from_archive.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/rm_from_archive.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
