#!/data/data/com.termux/files/usr/bin/env python
'\nMove the tests folders of the installed packages into ~/tmp/tests_dirs. Scans the Termux site-packages (skipping numpy, pandas, scipy and numba) for tests/test directories, moves each one to the destination with its package prefix and reports the results; -d only lists what would move.\n\nUsage:\n    move_tests_dirs [-d]\n\nExamples:\n    $ move_tests_dirs -d $ move_tests_dirs Runs as a script (python move_tests_dirs.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/move_tests_dirs.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/move_tests_dirs.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
