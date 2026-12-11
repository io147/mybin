#!/data/data/com.termux/files/usr/bin/env python
'\nList the installed packages by size in a table. Queries dpkg for the installed packages, caches the result in installed.json (-r refreshes it) and prints a width-adaptive table with human-readable sizes, optionally filtered to the biggest ones.\n\nUsage:\n    sorted_pkgs [-r] [N]\n\nExamples:\n    $ sorted_pkgs 20 Runs as a script (python sorted_pkgs.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/sorted_pkgs.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/sorted_pkgs.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
