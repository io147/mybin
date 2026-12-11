#!/data/data/com.termux/files/usr/bin/env python
'\nSort a Persian word-list file in Persian alphabetical order. Reads the lines of the file, sorts them with a Persian collation key (letter order and diacritic handling) and writes the sorted list back to the same file.\n\nUsage:\n    fasort FILE\n\nExamples:\n    $ fasort words.txt Runs as a script (python fasort.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/fasort.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/fasort.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
