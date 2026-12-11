#!/data/data/com.termux/files/usr/bin/env python
'\nPrint the first kilobyte of a file. Reads the file as UTF-8 (ignoring decode errors) and prints the first 1024 characters, falling back to a binary read when the text mode fails.\n\nUsage:\n    pyhead FILE\n\nExamples:\n    $ pyhead data.bin Runs as a script (python pyhead.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to documents_pdf/pyhead.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/pyhead.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
