#!/data/data/com.termux/files/usr/bin/env python
'\nDelete the lines of a file that are shorter than a minimum length. Every line whose stripped text is shorter than the threshold (10 characters by default) is dropped and the file is rewritten in place.\n\nUsage:\n    del10 FILE [MIN_LENGTH]\n\nExamples:\n    $ del10 links.txt 20 Runs as a script (python del10.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/del10.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/del10.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
