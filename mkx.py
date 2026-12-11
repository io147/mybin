#!/data/data/com.termux/files/usr/bin/env python
'\nMake scripts and binaries below the current directory executable. Adds the execute bits to the files that need them: scripts with a shebang, files in bin/sbin/.bin folders and shared objects, using a worker pool for the chmod calls.\n\nUsage:\n    mkx [paths ...]\n\nExamples:\n    $ mkx Runs as a script (python mkx.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/mkx.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/mkx.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
