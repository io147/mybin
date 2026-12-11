#!/data/data/com.termux/files/usr/bin/env python
'\nDelete Python build leftovers below the current directory. Removes build, dist and target directories, *.egg-info directories, stray PKG-INFO files and auto-generated setup.cfg files (the ones that only contain an empty [egg_info] section).\n\nUsage:\n    bbc\n\nExamples:\n    $ bbc Runs as a script (python bbc.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/bbc.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/bbc.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
