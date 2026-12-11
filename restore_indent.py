#!/data/data/com.termux/files/usr/bin/env python
'\nRestore indentation to unindented Python files.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/restore_indent.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/restore_indent.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
