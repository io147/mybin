#!/data/data/com.termux/files/usr/bin/env python
'\nDelete every __pycache__ directory below the current directory. Removes the bytecode caches with :func:`shutil.rmtree` and prints how many directories were deleted and how much space was freed.\n\nUsage:\n    pyco\n\nExamples:\n    $ pyco Runs as a script (python pyco.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/pyco.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/pyco.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
