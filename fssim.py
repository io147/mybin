#!/data/data/com.termux/files/usr/bin/env python
'\nGroup similar files by fuzzy hashing (ssdeep / ppdeep). Hashes every file, compares the digests by similarity score and prints the groups (optionally as a table), writing a report, a similarity matrix and a CSRF-free copy of the groups when asked. Useful for spotting near-duplicate documents or binaries.\n\nUsage:\n    fssim [paths ...]\n\nExamples:\n    $ fssim ~/documents Runs as a script (python fssim.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to git_github/fssim.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/fssim.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
