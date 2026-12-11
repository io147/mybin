#!/data/data/com.termux/files/usr/bin/env python
"\nSplit text files into chunks of at most ~16 000 characters. Cuts each file at a sentence or line boundary near the CHUNKSIZE limit (15 850 characters) and writes the parts as separate files, which keeps every chunk inside a model's context window.\n\nUsage:\n    s16 [files ...]\n\nExamples:\n    $ s16 article.txt Runs as a script (python s16.py) in the directory it should act on; the module can also be imported.\n\n"
# Compatibility launcher: source relocated to miscellaneous_review/s16.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/s16.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
