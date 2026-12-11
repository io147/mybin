#!/data/data/com.termux/files/usr/bin/env python
'\nCheck that the installed packages import and report the ones with newer releases. Imports every installed distribution, lists the failures with their error and queries PyPI for the latest versions, printing the packages that are out of date.\n\nUsage:\n    sanity-check\n\nExamples:\n    $ sanity-check Runs as a script (python sanity-check.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/sanity-check.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/sanity-check.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
