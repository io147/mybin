#!/data/data/com.termux/files/usr/bin/env python
'\nVerify that the shared objects below the current directory actually load. Loads each .so file with ctypes, reports the failures and writes a JSON report to /sdcard/soverify.log; a Python-API wrapper around the process keeps the interpreter stable while the libraries are probed.\n\nUsage:\n    soverify [paths ...]\n\nExamples:\n    $ soverify $PREFIX/lib Runs as a script (python soverify.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/soverify.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/soverify.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
