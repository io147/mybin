#!/data/data/com.termux/files/usr/bin/env python
'\nRemove comments from C/C++ files recursively.\n\n'
# Compatibility launcher: source relocated to text_language_translation/rmh.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/rmh.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
