#!/data/data/com.termux/files/usr/bin/env python
'\nStrip installed (dpkg) packages from a package list file, in place.\n\nUsage:\n    python strip_installed.py pkgs.txt\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/termux_strip_installed.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/termux_strip_installed.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
