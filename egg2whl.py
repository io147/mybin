#!/data/data/com.termux/files/usr/bin/env python
'\nConvert an unpacked .egg directory into a wheel. Reads PKG-INFO for the distribution name and version, writes a matching setup.py into a temporary copy of the egg and calls pip wheel on it, leaving the resulting .whl in the current directory.\n\nUsage:\n    egg2whl EGG_DIRECTORY\n\nExamples:\n    $ egg2whl ./SomePackage-1.0-py3.9.egg Runs as a script (python egg2whl.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/egg2whl.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/egg2whl.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
