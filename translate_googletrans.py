#!/data/data/com.termux/files/usr/bin/env python
'Translate text files in place with googletrans.\n\nChunks text into 2,000-character segments with retries and delay, persists progress in SQLite, processes files with a thread pool and interrupts cleanly on SIGINT.\n'
# Compatibility launcher: source relocated to text_language_translation/translate_googletrans.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/translate_googletrans.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
