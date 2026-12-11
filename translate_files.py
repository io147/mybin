#!/data/data/com.termux/files/usr/bin/env python
'\nTranslate text files into Vietnamese, Korean, Chinese or Russian (unified CLI).\n\n'
# Compatibility launcher: source relocated to text_language_translation/translate_files.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/translate_files.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
