#!/data/data/com.termux/files/usr/bin/env python
'\nRename a compiled extension to the Android CPython 3.14 file name. Takes the current file and a new stem and renames the file to <stem>.cpython-314-arm-linux-androideabi.so in the same directory.\n\nUsage:\n    raster FILE.so NEW_STEM\n\nExamples:\n    $ raster _speedups.so _speedups Runs as a script (python raster.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/raster.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/raster.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
