#!/data/data/com.termux/files/usr/bin/env python
'\nDecode the base64 lines of a file into binary files and keep only the failures in the source. Every non-empty line is decoded, after stripping a leading base64, data-URI prefix when present, and written to <sha256>.bin. Lines that fail are printed with their line number and left in the input file, so a repeated run continues where it stopped.\n\nUsage:\n    b642f FILE\n\nExamples:\n    $ b642f payloads.txt Runs as a script (python b642f.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/b642f.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/b642f.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
