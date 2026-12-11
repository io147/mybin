#!/data/data/com.termux/files/usr/bin/env python
'\nReinstall a list of apt packages one by one, logging the failures. Reads the package names from the given file and runs apt install --reinstall -y for each of them, appending the packages that fail to ~/reinstall_failed.txt.\n\nUsage:\n    reinstall_system_pkgs PACKAGE_LIST\n\nExamples:\n    $ reinstall_system_pkgs packages.txt Runs as a script (python reinstall_system_pkgs.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/reinstall_system_pkgs.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/reinstall_system_pkgs.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
