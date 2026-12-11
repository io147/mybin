#!/data/data/com.termux/files/usr/bin/env python
'\nFind duplicate files and replace them with symlinks (reversible).\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/symdups.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/symdups.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
