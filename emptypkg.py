#!/data/data/com.termux/files/usr/bin/env python
'\nFind Python packages and wheels that contain no importable code. Scans the given directories (or the current one) for .whl files whose RECORD lists nothing outside .dist-info and for installed *.dist-info directories without a module, then prints them, optionally writing the list to a CSV.\n\nUsage:\n    emptypkg [paths ...]\n\nExamples:\n    $ emptypkg ~/wheels Runs as a script (python emptypkg.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/emptypkg.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/emptypkg.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
