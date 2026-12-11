#!/data/data/com.termux/files/usr/bin/env python
'\nWrite the English side of a bilingual JSON list to a text file. Loads the JSON records, writes the en field of each entry, one per line, to a .txt file next to the input and prints the path.\n\nUsage:\n    save_en FILE.json\n\nExamples:\n    $ save_en pairs.json Runs as a script (python save_en.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/save_en.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/save_en.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
