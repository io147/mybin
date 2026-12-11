#!/data/data/com.termux/files/usr/bin/env python
'\nPrint the Requires-Dist entries of an installed package, or dump them all. With a package name the declared dependencies are printed one per line; without arguments every installed distribution is read and the mapping is written to requirements.json.\n\nUsage:\n    get_req [PACKAGE]\n\nExamples:\n    $ get_req requests $ get_req Runs as a script (python get_req.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/get_req.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/get_req.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
