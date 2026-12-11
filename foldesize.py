#!/data/data/com.termux/files/usr/bin/env python
'\nDistribute current-directory items into N size-balanced folders named by size range.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/foldesize.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/foldesize.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
