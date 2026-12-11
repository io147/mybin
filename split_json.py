#!/data/data/com.termux/files/usr/bin/env python
'\nWrite every value of a JSON list of objects to its own text file. Reads the list, skips the entries that are not objects and writes each key/value pair to a .txt file named after the key, adding an index suffix when the name is already taken.\n\nUsage:\n    split_json INPUT.json\n\nExamples:\n    $ split_json records.json Runs as a script (python split_json.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to data_formats_databases/split_json.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/split_json.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
