#!/data/data/com.termux/files/usr/bin/env python
'\nMake Python string literals escape-safe so they stop warning. Scans string tokens for invalid escapes and rewrites the literal either as a raw string or with the backslashes doubled, then writes the module back when something changed. Files are collected recursively from the current directory.\n\nUsage:\n    fixcape\n\nExamples:\n    $ fixcape Runs as a script (python fixcape.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/fixcape.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/fixcape.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
