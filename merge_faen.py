#!/data/data/com.termux/files/usr/bin/env python
'\nMerge Persian↔English translation pairs and keep the untranslated words aside. Pairs the input files, loads the existing translations, merges the new entries and appends the words that could not be matched to the failed list, logging progress with loguru and saving as it goes.\n\nUsage:\n    merge_faen\n\nExamples:\n    $ merge_faen Runs as a script (python merge_faen.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/merge_faen.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/merge_faen.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
