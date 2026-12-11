#!/data/data/com.termux/files/usr/bin/env python
'\nFlatten a directory tree, moving every file into one folder. Moves all files from the sub-directories into the target directory, renaming on collision so nothing is overwritten, and removes the directories that became empty.\n\nUsage:\n    flaten [SOURCE_DIR] [TARGET_DIR]\n\nExamples:\n    $ flaten ~/downloads ~/flat Runs as a script (python flaten.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/flaten.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/flaten.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
