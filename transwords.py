#!/data/data/com.termux/files/usr/bin/env python
'\nTranslate a word list to Persian in parallel and save it as JSON. Splits words.txt into ~4500-character chunks, translates each chunk with deep_translator in a process pool and merges the results into fa_en.json, logging the failures.\n\nUsage:\n    transwords\n\nExamples:\n    $ transwords Runs as a script (python transwords.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/transwords.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/transwords.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
