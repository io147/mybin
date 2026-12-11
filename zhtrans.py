#!/data/data/com.termux/files/usr/bin/env python
'\nUnified Chinese-to-English translation utility.\n\n'
# Compatibility launcher: source relocated to text_language_translation/zhtrans.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/zhtrans.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
