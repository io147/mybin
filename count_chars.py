#!/data/data/com.termux/files/usr/bin/env python
'\nPrint the number of characters in a text file. Reads the file as UTF-8 and reports len(text); a missing file prints an error and exits with status 1.\n\nUsage:\n    count_chars FILE\n\nExamples:\n    $ count_chars article.txt Runs as a script (python count_chars.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to git_github/count_chars.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/count_chars.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
