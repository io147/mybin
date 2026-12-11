#!/data/data/com.termux/files/usr/bin/env python
'\nList functions and classes that contain nothing but a docstring. Parses every .py file below the current directory and prints file:line: kind name for each definition whose body is a single string literal, i.e. a placeholder that was never implemented.\n\nUsage:\n    ftak\n\nExamples:\n    $ ftak Runs as a script (python ftak.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/ftak.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/ftak.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
