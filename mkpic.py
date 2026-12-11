#!/data/data/com.termux/files/usr/bin/env python
'\nCompile Python files to bytecode, optionally deleting the sources. Runs compileall over the files or directories given (default: every .py below the current directory, in a worker pool) with the chosen --optimize level; --legacy writes the .pyc next to the source instead of __pycache__ and REMOVE_ORIG deletes the .py afterwards.\n\nUsage:\n    mkpic [-o LEVEL] [-l] [paths ...]\n\nExamples:\n    $ mkpic -o 2 pkg/ Runs as a script (python mkpic.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/mkpic.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/mkpic.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
