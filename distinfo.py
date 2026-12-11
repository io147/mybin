#!/data/data/com.termux/files/usr/bin/env python
'\nList the packages that are installed with more than one version. Reads the .dist-info/.egg-info directory names of every site-packages location and prints the packages whose name appears with several versions, so leftovers from earlier installs become visible.\n\nUsage:\n    distinfo\n\nExamples:\n    $ distinfo Runs as a script (python distinfo.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/distinfo.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/distinfo.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
