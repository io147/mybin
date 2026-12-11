#!/data/data/com.termux/files/usr/bin/env python
'\nMove a directory into ~/repos. Resolves the given path, moves it into ~/repos under the same name and appends a numeric suffix when that name is taken.\n\nUsage:\n    tore PATH\n\nExamples:\n    $ tore ~/Downloads/project Runs as a script (python tore.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/tore.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/tore.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
