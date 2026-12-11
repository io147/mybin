#!/data/data/com.termux/files/usr/bin/env python
'\nTranslate non-English string literals in Python scripts in place.\n\n'
# Compatibility launcher: source relocated to text_language_translation/translate_py_literals.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/translate_py_literals.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
