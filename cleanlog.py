#!/data/data/com.termux/files/usr/bin/env python
'\nTurn raw terminal log captures into plain text. Applies carriage-return overwrites and backspaces the way a terminal would, strips ANSI escape sequences and remaining control characters and collapses long runs of blank lines. Without arguments every .txt/.log file below the current directory is processed.\n\nUsage:\n    cleanlog [files ...]\n\nExamples:\n    $ cleanlog build.log Runs as a script (python cleanlog.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/cleanlog.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/cleanlog.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
