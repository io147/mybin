#!/data/data/com.termux/files/usr/bin/env python
'\nVerify that installed packages import and compare their versions with PyPI. Lists the installed distributions, tries to import each one, asks the PyPI JSON API for the latest release and prints the packages that fail to import or are outdated, with a summary count.\n\nUsage:\n    pysanity-check\n\nExamples:\n    $ pysanity-check Runs as a script (python pysanity-check.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/pysanity-check.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/pysanity-check.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
