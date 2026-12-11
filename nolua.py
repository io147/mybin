#!/data/data/com.termux/files/usr/bin/env python
'\nList the sub-directories of the current directory that contain no Lua files. Recursively checks each top-level folder for .lua sources and prints the names of the ones that have none. move_to_start copies such a folder into the vim plugin start directory and removes the original.\n\nUsage:\n    nolua\n\nExamples:\n    $ nolua Runs as a script (python nolua.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/nolua.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/nolua.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
