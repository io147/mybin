#!/data/data/com.termux/files/usr/bin/env python
'\nInitialize a minimal single-module Python project with one CLI entry point.\n\nUsage:\n    python init_python_project.py myproject --entry myproject python init_python_project.py myproject --entry mycli --author "Your Name" --email you@example.com\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/pyproj_single.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/pyproj_single.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
