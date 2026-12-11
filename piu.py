#!/data/data/com.termux/files/usr/bin/env python
'\nUninstall pip packages by name or by substring. Matches the arguments against the installed distribution names and calls pip uninstall -y for the matches. -w treats the arguments as substrings instead of exact names.\n\nUsage:\n    piu [-w] PATTERN [PATTERN ...]\n\nExamples:\n    $ piu requests $ piu -w numpy Runs as a script (python piu.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/piu.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/piu.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
