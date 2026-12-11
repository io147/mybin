#!/data/data/com.termux/files/usr/bin/env python
'\nRemove the already-installed packages and the stdlib names from a requirements file. Normalises the requirement names, drops the ones that are installed or part of the standard library, sorts the result and rewrites the file in place, printing how many entries were removed.\n\nUsage:\n    strip_installed_pkgs [requirements.txt]\n\nExamples:\n    $ strip_installed_pkgs Runs as a script (python strip_installed_pkgs.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/strip_installed_pkgs.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/strip_installed_pkgs.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
