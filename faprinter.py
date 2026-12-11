#!/data/data/com.termux/files/usr/bin/env python
'\nPrint a file line by line with correct right-to-left rendering. Each line is passed through faprint (the Persian text shaper) and printed, so mixed Persian/English text keeps its visual order in a terminal.\n\nUsage:\n    faprinter FILE\n\nExamples:\n    $ faprinter poem.txt Runs as a script (python faprinter.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/faprinter.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/faprinter.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
