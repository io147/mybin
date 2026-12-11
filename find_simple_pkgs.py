#!/data/data/com.termux/files/usr/bin/env python
'\nfind_simple_pkgs.py\n\nScan the *system* site-packages and report distributions that are\n\n  * pure Python (no compiled extension modules anywhere inside),\n  * NOT editable installs, and\n  * structurally trivial, i.e. exactly one of:\n        1. a single top-level  <name>.py  module file, or\n        2. a single top-level  <name>/  package directory whose only\n           contents are __init__.py, or __init__.py + exactly one\n           other .py file (e.g. __init__.py + core.py).\n\nMatching distribution names are written to ./found.txt (one per line).\n\nRequires Python >= 3.12 (uses pathlib.Path.walk).\nTested on Termux / CPython 3.14.\n'
# Compatibility launcher: source relocated to miscellaneous_review/find_simple_pkgs.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/find_simple_pkgs.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
