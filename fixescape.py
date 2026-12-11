#!/data/data/com.termux/files/usr/bin/env python
'\nFind and fix the invalid escape sequences of Python string literals. Compiles each file with the warnings promoted to errors, locates the offending literals with tokenize, asks to make them raw or to double the backslash and with -a applies the fixes in a pool.\n\nUsage:\n    fixescape [-a] [path]\n\nPositional arguments:\n    path Directory to scan (default: current directory)\n\nOptions:\n    -a, --apply Update inplace in -a mode to fix issues (convert to raw regex)\n\nExamples:\n    $ fixescape -a src/\n\nCommand-line script:\n    run python fixescape.py or the fixescape command.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/fixescape.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/fixescape.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
