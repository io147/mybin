#!/data/data/com.termux/files/usr/bin/env python
'\nLower-case the whole content of a text file. Reads the file as UTF-8, applies :meth:`str.lower` to the entire text and writes it back in place.\n\nUsage:\n    lowerer FILE\n\nExamples:\n    $ lowerer notes.txt Runs as a script (python lowerer.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/lowerer.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/lowerer.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
