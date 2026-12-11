#!/data/data/com.termux/files/usr/bin/env python
"\nRebuild the __init__.py of a package from its modules' public names. Collects the public definitions per module in a process pool, merges them with the declarations already present in __init__.py and writes a new file that imports everything (backing up the previous version).\n\nUsage:\n    mkinit2 [package_dir]\n\nExamples:\n    $ mkinit2 mypkg/ Runs as a script (python mkinit2.py) in the directory it should act on; the module can also be imported.\n\n"
# Compatibility launcher: source relocated to python_dev_packaging/mkinit2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/mkinit2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
