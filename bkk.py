#!/data/data/com.termux/files/usr/bin/env python
'\nDelete every *.bak file under the current directory. Walks the tree, prints each backup file relative to the current directory and unlinks it.\n\nUsage:\n    bkk\n\nExamples:\n    $ bkk Runs as a script (python bkk.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/bkk.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/bkk.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
