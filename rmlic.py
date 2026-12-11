#!/data/data/com.termux/files/usr/bin/env python
'\nRemove license header blocks from source files. Loads the known license patterns from /sdcard/lic, deletes the matching blocks (with the surrounding blank lines) from the files below the current directory and reports what changed.\n\nUsage:\n    rmlic [paths ...]\n\nExamples:\n    $ rmlic src/ Runs as a script (python rmlic.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to git_github/rmlic.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/rmlic.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
