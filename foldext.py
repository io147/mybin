#!/data/data/com.termux/files/usr/bin/env python
'Move files into per-extension folders below the current directory.\n\nWalks the tree, creates one folder per lowercased extension (no_extension when absent) and moves each file into it; hidden files and .git are skipped.\n'
# Compatibility launcher: source relocated to filesystem_cleanup/foldext.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/foldext.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
