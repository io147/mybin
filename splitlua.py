#!/data/data/com.termux/files/usr/bin/env python
'\nSplit a combined Lua plugin spec file into individual files.\n\nEach section is delimited by a top-level comment line of the form:\n    -- <filename>.lua\n\nThe content of each section is written to a file named after that header\n(e.g. `-- Comment.lua` -> `Comment.lua`).\n\nUsage:\n    python split_lua.py <input_file> [output_dir]\n'
# Compatibility launcher: source relocated to miscellaneous_review/splitlua.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/splitlua.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
