#!/data/data/com.termux/files/usr/bin/env python
'\nList the empty .whl files in the current directory. A wheel counts as empty when its RECORD only mentions files inside the .dist-info directory, i.e. the package ships metadata but no importable code. Corrupt archives are ignored.\n\nUsage:\n    emptywhl\n\nExamples:\n    $ emptywhl Runs as a script (python emptywhl.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/emptywhl.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/emptywhl.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
