#!/data/data/com.termux/files/usr/bin/env python
'\nStrip the leading and trailing whitespace of every line of a file. Rewrites the file with each line stripped on both sides, printing <file> cleaned. or the error when the file is missing.\n\nUsage:\n    striper FILE\n\nExamples:\n    $ striper notes.txt Runs as a script (python striper.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/striper.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/striper.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
