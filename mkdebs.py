#!/data/data/com.termux/files/usr/bin/env python
'\nRepackage installed apt packages as .deb files. Uses python-apt to list the installed packages and their file lists, rebuilds a control file and a data.tar.xz from the files on disk and assembles a real .deb with unix_ar under ~/debs.\n\nUsage:\n    mkdebs [packages ...]\n\nExamples:\n    $ mkdebs bash curl Runs as a script (python mkdebs.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/mkdebs.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/mkdebs.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
