#!/data/data/com.termux/files/usr/bin/env python
'\nMove every .whl below the current directory to /sdcard/whl. Finds the wheels recursively, overwrites the targets of the same name in /sdcard/whl and deletes the source copies.\n\nUsage:\n    www\n\nExamples:\n    $ www Runs as a script (python www.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/www.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/www.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
