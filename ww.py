#!/data/data/com.termux/files/usr/bin/env python
'\nBuild a wheel from the current directory into /sdcard/whl. Changes to the parent directory and runs wheel pack on the current one with -d /sdcard/whl as the destination.\n\nUsage:\n    ww\n\nExamples:\n    $ cd mypkg && ww Runs as a script (python ww.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/ww.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/ww.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
