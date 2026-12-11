#!/data/data/com.termux/files/usr/bin/env python
'\nCompare two text files and report the differing line numbers. Prints the line count of both files, how many lines they share and the one-based numbers of the lines that only occur in one of them.\n\nUsage:\n    pdif FILE1 FILE2\n\nExamples:\n    $ pdif old.txt new.txt Runs as a script (python pdif.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to git_github/pdif.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/pdif.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
