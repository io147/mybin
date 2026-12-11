#!/data/data/com.termux/files/usr/bin/env python
'\nDetect misspelled words in filenames recursively.\n\n'
# Compatibility launcher: source relocated to text_language_translation/spell_fnames.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/spell_fnames.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
