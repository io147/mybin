#!/data/data/com.termux/files/usr/bin/env python
'\nMove wheels that contain no code into an empty_wheels folder. A .whl is empty when it has no .py/.pyi/.so member; those files are reported and moved into ./empty_wheels, invalid archives are skipped with a warning.\n\nUsage:\n    find_empty_wheels\n\nExamples:\n    $ find_empty_wheels Runs as a script (python find_empty_wheels.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/find_empty_wheels.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/find_empty_wheels.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
