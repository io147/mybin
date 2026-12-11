#!/data/data/com.termux/files/usr/bin/env python
'\nJoin all non-empty lines of a file into a single line. Strips the line endings, concatenates the remaining text and appends one final newline, rewriting the file in place.\n\nUsage:\n    joinlines FILE\n\nExamples:\n    $ joinlines words.txt Runs as a script (python joinlines.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/joinlines.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/joinlines.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
