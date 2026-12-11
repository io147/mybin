#!/data/data/com.termux/files/usr/bin/env python
'\nInteractive disk-usage browser in the terminal. Scans the given directory with a worker pool, shows the entries as a navigable list with size bars and lets you descend into folders or go back with the arrow keys and Enter/Escape.\n\nUsage:\n    pygdu [DIRECTORY]\n\nExamples:\n    $ pygdu ~ Runs as a script (python pygdu.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/pygdu.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/pygdu.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
