#!/data/data/com.termux/files/usr/bin/env python
'\nStrip the docstrings from Python files with libcst. Removes the module, class and function docstrings (optionally only the short ones), collapses the emptied bodies to pass, keeps the formatting of the rest of the code intact and processes the tree in a worker pool with a per-file report.\n\nUsage:\n    stripy [paths ...]\n\nExamples:\n    $ stripy pkg/ Runs as a script (python stripy.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/stripy.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/stripy.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
