#!/data/data/com.termux/files/usr/bin/env python
'Move files belonging to installed packages into ~/tmp/pkgs/<package>.\n\nRun from inside site-packages; accepts package names, wildcards or `all`, preserves the site-packages layout, and can move or delete emptied source directories. --dry-run previews.\n'
# Compatibility launcher: source relocated to python_dev_packaging/move_pkg_files.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/move_pkg_files.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
