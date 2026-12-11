#!/data/data/com.termux/files/usr/bin/env python
'\nCompress Python sources by renaming names, dropping docstrings and self-extracting the result. Strips the docstrings and annotations, removes the unused stdlib imports, renames the local names to short ones, joins the simple statements and optionally emits a single self-decoding b85/zlib payload, keeping the builtins and the protected names untouched.\n\nUsage:\n    squizer [paths ...] [--payload]\n\nExamples:\n    $ squizer script.py Runs as a script (python squizer.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/squizer.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/squizer.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
