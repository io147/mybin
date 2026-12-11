#!/data/data/com.termux/files/usr/bin/env python
'\nFix unbalanced or JSON-bracket parentheses inside the strings of a JSON file. Walks every string value, converts [/{ into ( (and the closing counterparts) and pads missing parentheses, then validates the result with :func:`json.loads` and rewrites the file with two-space indentation.\n\nUsage:\n    fixparanthes FILE.json\n\nExamples:\n    $ fixparanthes data.json Runs as a script (python fixparanthes.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to data_formats_databases/fixparanthes.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/fixparanthes.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
