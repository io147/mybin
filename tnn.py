#!/data/data/com.termux/files/usr/bin/env python
'\nReplace the tabs of text files with four spaces. Walks the given paths (or all non-binary files below the current directory), rewrites the files that contain a tab and reports the ones that were updated.\n\nUsage:\n    tnn [paths ...]\n\nExamples:\n    $ tnn src/ Runs as a script (python tnn.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/tnn.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/tnn.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
