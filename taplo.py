#!/data/data/com.termux/files/usr/bin/env python
'\nA pure-Python TOML formatter. Tokenizes the document, builds a small AST (tables, arrays of tables, key/value pairs), normalises the spacing, the indentation and the quote style of the keys and values and prints the formatted TOML, with the formatting rules held in FormatConfig.\n\nUsage:\n    taplo [FILE]\n\nExamples:\n    $ taplo pyproject.toml Runs as a script (python taplo.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/taplo.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/taplo.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
