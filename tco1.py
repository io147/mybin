#!/data/data/com.termux/files/usr/bin/env python
'\nTranslate a word-list file into a JSON mapping on Termux.\n\n'
# Compatibility launcher: source relocated to text_language_translation/tco1.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/tco1.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
