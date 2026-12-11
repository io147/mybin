#!/data/data/com.termux/files/usr/bin/env python
'\nBrowse the files of the current directory with a curses preview. Lists the directory in a curses window, shows the first 20 lines of the highlighted file and lets you move with the arrow keys and quit with q.\n\nUsage:\n    quickview\n\nExamples:\n    $ quickview Runs as a script (python quickview.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/quickview.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/quickview.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
