#!/data/data/com.termux/files/usr/bin/env python
'\nFormat Python files (black, yapf, autopep8, ruff and more).\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/yap2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/yap2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
