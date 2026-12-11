#!/data/data/com.termux/files/usr/bin/env python
'\nSort a text file and remove the duplicate lines. Reads the file (optionally only the START_LINE..END_LINE range), sorts and deduplicates the lines, using an mmap and chunked processing for large files, and writes the result back in place. --quiet suppresses the progress output.\n\nUsage:\n    soniq FILE [START_LINE END_LINE] [--quiet]\n\nExamples:\n    $ soniq words.txt $ soniq dump.txt 100 2000 -q Runs as a script (python soniq.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/soniq.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/soniq.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
