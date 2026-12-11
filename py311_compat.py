#!/data/data/com.termux/files/usr/bin/env python
'\nFind .py files in the current directory (recursively) that:\n  - compile successfully with Python 3.14 (current interpreter)\n  - fail to compile with Python 3.11\n\nRequires: python3.14 (as current interpreter) and python3.11 binary on PATH.\n'
# Compatibility launcher: source relocated to filesystem_cleanup/py311_compat.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/py311_compat.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
