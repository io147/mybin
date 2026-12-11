#!/data/data/com.termux/files/usr/bin/env python
'\nDetect and optionally autofix misspelled words in a file using parallel processing.\n\n'
# Compatibility launcher: source relocated to text_language_translation/speller.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/speller.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
