#!/data/data/com.termux/files/usr/bin/env python
'\nEmpty every repository below the current directory, keeping only its .git folder. For each .git directory found it removes all sibling files and folders, leaving a clean checkout directory with the history in place. This is destructive: run it from the tree you want to strip and keep a backup.\n\nUsage:\n    jg\n\nExamples:\n    $ jg Irreversible — it deletes the working tree of every repository below the current directory.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/jg.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/jg.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
