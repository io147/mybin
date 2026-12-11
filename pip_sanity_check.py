#!/data/data/com.termux/files/usr/bin/env python
'\nCheck that every installed distribution can still be imported. Imports each package reported by importlib.metadata.distributions() and prints the failures (with the exception) plus a summary of how many packages import cleanly.\n\nUsage:\n    pip_sanity_check\n\nExamples:\n    $ pip_sanity_check Runs as a script (python pip_sanity_check.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/pip_sanity_check.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/pip_sanity_check.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
