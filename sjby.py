#!/data/data/com.termux/files/usr/bin/env python
'\nRewrite a JSON object with its keys sorted by length. Loads the file, sorts the items by key length (or by the length of the value list with -v), re-serialises with two-space indentation and writes it back after a round-trip validation.\n\nUsage:\n    sjby [-v] FILE.json\n\nExamples:\n    $ sjby words.json Runs as a script (python sjby.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to data_formats_databases/sjby.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/sjby.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
