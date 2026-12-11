#!/data/data/com.termux/files/usr/bin/env python
'\nGenerate .pyi stub files for Python modules with stubgen. Runs stubgen on the files named on the command line, or on every .py file below the current directory, skipping modules whose stub already exists and summarising the files that still have no stub.\n\nUsage:\n    create_stub [files ...]\n\nExamples:\n    $ create_stub pkg/ Runs as a script (python create_stub.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/create_stub.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/create_stub.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
