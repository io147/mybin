#!/data/data/com.termux/files/usr/bin/env python
'\nSplit a text file into chunks, translate each chunk, and save results to JSON.\n\n'
# Compatibility launcher: source relocated to text_language_translation/tchunks.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/tchunks.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
