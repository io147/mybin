#!/data/data/com.termux/files/usr/bin/env python
'\nMove a range of lines from one file to the end of another. Appends lines start through end (one-based, inclusive) to the destination file and removes them from the source, both edited in place.\n\nUsage:\n    mvl SRC_FILE START_LINE END_LINE DEST_FILE\n\nExamples:\n    $ mvl notes.txt 10 20 archive.txt Runs as a script (python mvl.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to archive_compression/mvl.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/mvl.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
