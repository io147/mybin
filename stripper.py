#!/data/data/com.termux/files/usr/bin/env python
'\nstrip comments from files that use # as comment char\n\n'
# Compatibility launcher: source relocated to text_language_translation/stripper.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/stripper.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
