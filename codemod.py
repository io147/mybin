#!/data/data/com.termux/files/usr/bin/env python
'Codemod dh.cprint calls with legacy color names to keyword arguments.\n\nTargets the second positional argument (foreground) and an on_-prefixed third (background) of cprint calls when their value is a known legacy color name, rewriting them as color= keyword arguments. Default is dry-run; --write applies.\n'
# Compatibility launcher: source relocated to miscellaneous_review/codemod.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/codemod.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
