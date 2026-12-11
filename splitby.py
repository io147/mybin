#!/data/data/com.termux/files/usr/bin/env python
'\nPut every occurrence of a delimiter on its own line. Splits the file on the delimiter, strips each part and rewrites the file with one part per line followed by the delimiter.\n\nUsage:\n    splitby FILE DELIMITER\n\nExamples:\n    $ splitby tags.txt , Runs as a script (python splitby.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/splitby.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/splitby.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
