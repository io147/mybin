#!/data/data/com.termux/files/usr/bin/env python
'\nRank the function and class names used in a tree by how often they are referenced. Scans Python sources, wheels and tarballs (including .tar.zst), collects the defined functions/classes and every name or attribute use, and writes func.json and class.json sorted by usage count. Generic names such as main or run are ignored.\n\nUsage:\n    funclass_names\n\nExamples:\n    $ funclass_names Runs as a script (python funclass_names.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/funclass_names.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/funclass_names.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
