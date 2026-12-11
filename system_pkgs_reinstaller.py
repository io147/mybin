#!/data/data/com.termux/files/usr/bin/env python
'\nReinstall a list of apt packages with resumable progress. Reads the package names, keeps the completed ones in a .progress JSON file so an interrupted run can continue, clears the cached .deb files after each install and retries the apt install --reinstall failures.\n\nUsage:\n    system_pkgs_reinstaller PACKAGE_LIST\n\nExamples:\n    $ system_pkgs_reinstaller pkgs.txt Runs as a script (python system_pkgs_reinstaller.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/system_pkgs_reinstaller.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/system_pkgs_reinstaller.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
