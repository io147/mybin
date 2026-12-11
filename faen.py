#!/data/data/com.termux/files/usr/bin/env python
'\nBrowse a Persian↔English dictionary interactively in the terminal. Loads the JSON mapping from /sdcard/dic/dic.json into both directions, then offers a prompt with lookup, :list, :stats, :export (CSV), :random and fuzzy suggestions for near misses. New or edited entries are written back to the same JSON file.\n\nUsage:\n    faen [DICTIONARY.json]\n\nExamples:\n    $ faen Runs as a script (python faen.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/faen.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/faen.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
