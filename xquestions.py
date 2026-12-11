#!/data/data/com.termux/files/usr/bin/env python
'\nExtract sentences ending with Persian or English question marks into q.txt.\n\n'
# Compatibility launcher: source relocated to text_language_translation/xquestions.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/xquestions.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
