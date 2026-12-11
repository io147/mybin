#!/data/data/com.termux/files/usr/bin/env python
'\nBuild a wheel for every setup.py found below the current directory. Runs python setup.py bdist_wheel in the parent directory of each setup.py with a worker pool and finally lists the .whl files that were produced.\n\nUsage:\n    buildr\n\nExamples:\n    $ buildr Runs as a script (python buildr.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/buildr.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/buildr.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
