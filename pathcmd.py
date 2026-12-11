#!/data/data/com.termux/files/usr/bin/env python
'\nPrint every directory on PATH, one per line. Splits $PATH on colons and prints the entries in order, which makes it easy to spot duplicates or stale directories.\n\nUsage:\n    pathcmd\n\nExamples:\n    $ pathcmd Runs as a script (python pathcmd.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/pathcmd.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/pathcmd.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
