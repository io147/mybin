#!/data/data/com.termux/files/usr/bin/env python
'\nUnified recursive file/folder watcher.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/watcher.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/watcher.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
