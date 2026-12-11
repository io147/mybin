#!/data/data/com.termux/files/usr/bin/env python
'\nDelete tiny text files below the current directory. Binary files are skipped; a text file is removed when it is under 100 bytes or has fewer than three lines, which clears placeholder and accidental files.\n\nUsage:\n    delshort\n\nExamples:\n    $ delshort Runs as a script (python delshort.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/delshort.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/delshort.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
