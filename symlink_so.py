#!/data/data/com.termux/files/usr/bin/env python
'\nCreate the .so.0/.so.1 symlinks of the libraries in ~/.local/lib. Skips the files that are already symlinks or carry a version suffix, derives the libfoo.so base name, repairs the wrong links and points libfoo.so.0 and libfoo.so.1 at it, which is what the loaders of the Termux builds expect.\n\nUsage:\n    symlink_so\n\nExamples:\n    $ symlink_so Runs as a script (python symlink_so.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to archive_compression/symlink_so.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/symlink_so.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
