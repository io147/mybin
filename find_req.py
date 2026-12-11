#!/data/data/com.termux/files/usr/bin/env python
'\nFind the installed distributions that depend on a given package. Scans the METADATA files of the user site-packages for a Requires-Dist: line mentioning the package name and prints the distribution directory names that match.\n\nUsage:\n    find_req PACKAGE\n\nExamples:\n    $ find_req requests The scan root is the module constant cwd; adjust it for other Python versions.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/find_req.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/find_req.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
