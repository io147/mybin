#!/data/data/com.termux/files/usr/bin/env python
'\nEmpty a file by truncating it to zero bytes. Writes an empty string to the given path, which clears the content while keeping the file (and its permissions) in place.\n\nUsage:\n    empt FILE\n\nExamples:\n    $ empt notes.log Runs as a script (python empt.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/empt.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/empt.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
