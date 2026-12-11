#!/data/data/com.termux/files/usr/bin/env python
'\nNormalize the file names of the current directory to lowercase snake style. Lower-cases the stem, drops punctuation other than _/-, replaces spaces with underscores, collapses repeats and lower-cases the extension, keeping the existing files under a unique name when a rename would collide.\n\nUsage:\n    loname\n\nExamples:\n    $ loname Runs as a script (python loname.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/loname.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/loname.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
