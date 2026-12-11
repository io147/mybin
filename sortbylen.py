#!/data/data/com.termux/files/usr/bin/env python
'\nSort the lines of a file by their length. Reads the file keeping the line endings, sorts the lines by length (-r for the longest first) and writes them back in place.\n\nUsage:\n    sortbylen [-r] FILE\n\nExamples:\n    $ sortbylen words.txt -r Runs as a script (python sortbylen.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to documents_pdf/sortbylen.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/sortbylen.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
