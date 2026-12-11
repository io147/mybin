#!/data/data/com.termux/files/usr/bin/env python
'\nRun ruff over the Python files below the current directory. Includes the extension-less files whose first line looks like a Python script, skips binaries and caches, and invokes ruff check (optionally with the arguments given on the command line).\n\nUsage:\n    pyruf [ruff arguments ...]\n\nExamples:\n    $ pyruf --fix Runs as a script (python pyruf.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/pyruf.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/pyruf.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
