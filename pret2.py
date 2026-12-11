#!/data/data/com.termux/files/usr/bin/env python
'\nFormat JavaScript, CSS, HTML, JSON and TypeScript files with prettier. Walks the current directory for the supported extensions (.min.js/.min.css/.d.ts excluded), runs prettier on each file with a timeout in a worker pool, and moves the files that fail into an error folder with a unique name. A summary of changed/failed files is printed at the end.\n\nUsage:\n    pret2\n\nExamples:\n    $ pret2 Runs as a script (python pret2.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/pret2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/pret2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
