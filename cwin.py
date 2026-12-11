#!/data/data/com.termux/files/usr/bin/env python
'\nDelete macOS and Windows clutter files from a directory tree. Matches the usual artefacts (.DS_Store, ._*, .Trashes, Thumbs.db, desktop.ini, *.exe, *.dll, *.lnk ...) while walking the given paths, and removes them or lists them in dry-run mode.\n\nUsage:\n    cwin [paths ...]\n\nExamples:\n    $ cwin ~/downloads --dry-run Runs as a script (python cwin.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/cwin.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/cwin.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
