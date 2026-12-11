#!/data/data/com.termux/files/usr/bin/env python
'\nPoint the abi of the setup.py files below the current directory at the running CPython. Derives cp3N from the interpreter version, rewrites the Cython/python abi= entries that use another version and reports the touched files.\n\nUsage:\n    update_abi\n\nExamples:\n    $ update_abi Runs as a script (python update_abi.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/update_abi.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/update_abi.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
