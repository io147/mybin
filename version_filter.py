#!/data/data/com.termux/files/usr/bin/env python
'\nDelete the outdated and the unwanted wheel files of the current directory. Parses the name-version-python-tag.whl names, keeps only the newest dated build of each package and also removes the py3-none-any builds of the packages on the blocklist (pycryptodome, matplotlib), printing every deletion.\n\nUsage:\n    version_filter\n\nExamples:\n    $ cd ~/wheels && version_filter Runs as a script (python version_filter.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/version_filter.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/version_filter.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
