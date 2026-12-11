#!/data/data/com.termux/files/usr/bin/env python
'\nReverse the keys and values of a JSON dictionary in place. Loads the mapping, swaps keys with values, and writes the result back to the same file with two-space indentation and sorted keys.\n\nUsage:\n    revdic FILE.json\n\nExamples:\n    $ revdic words.json Runs as a script (python revdic.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to data_formats_databases/revdic.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/revdic.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
