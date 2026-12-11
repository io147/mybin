#!/data/data/com.termux/files/usr/bin/env python
'\nScan archives in a directory (sizes, integrity, extraction).\n\n'
# Compatibility launcher: source relocated to git_github/xreport2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/xreport2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
