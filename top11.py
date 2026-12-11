#!/data/data/com.termux/files/usr/bin/env python
'\nShow the largest files below the current directory in a table. Sorts the files by size, truncates the long paths and prints the top N (11 by default) with their human-readable sizes in aligned columns.\n\nUsage:\n    top11 [N]\n\nExamples:\n    $ top11 20 Runs as a script (python top11.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/top11.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/top11.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
