#!/data/data/com.termux/files/usr/bin/env python
'Extract English words from files with NLTK.\n\nTokenizes each file with word_tokenize, keeps tokens present in the NLTK words corpus and aggregates per-file sets with a process pool.\n'
# Compatibility launcher: source relocated to text_language_translation/xen_words.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/xen_words.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
