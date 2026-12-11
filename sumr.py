#!/data/data/com.termux/files/usr/bin/env python
'\nUnified text summarizer (NLTK / NLTK-simple / Sumy backends).\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/sumr.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/sumr.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
