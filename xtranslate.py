#!/data/data/com.termux/files/usr/bin/env python
'Translate text and source files in place with deep_translator.\n\nWalks the target files (.txt/.md/.py/.js/...), translates their contents via GoogleTranslator into the requested language and writes the result back atomically with a process pool.\n'
# Compatibility launcher: source relocated to text_language_translation/xtranslate.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/xtranslate.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
