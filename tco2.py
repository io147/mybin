#!/data/data/com.termux/files/usr/bin/env python
'\nTranslate a one-word-per-line file into a JSON mapping.\n\n'
# Compatibility launcher: source relocated to text_language_translation/tco2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/tco2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
