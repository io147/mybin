#!/data/data/com.termux/files/usr/bin/env python
'\nFlag .py file names that shadow a standard-library or installed third-party module. Compares the stem of every Python file below the current directory against :data:`sys.stdlib_module_names` and against the distribution names listed in /sdcard/data/pip.txt (pip freeze output), and exits with status 1 when a conflict is found.\n\nUsage:\n    check_fname_conflict\n\nExamples:\n    $ check_fname_conflict Runs as a script (python check_fname_conflict.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/check_fname_conflict.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/check_fname_conflict.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
