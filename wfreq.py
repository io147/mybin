#!/data/data/com.termux/files/usr/bin/env python
'\nCollect the words missing from the dictionary into ~/.personal_dict. Extracts the words from the text files below the current directory in a process pool, keeps the ones the spellchecker does not know and appends them to the personal dictionary used by the spelling checks.\n\nUsage:\n    wfreq [paths ...]\n\nExamples:\n    $ wfreq ~/notes Runs as a script (python wfreq.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/wfreq.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/wfreq.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
