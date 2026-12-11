#!/data/data/com.termux/files/usr/bin/env python
'\nFind Python files with similar definitions by hashing their AST nodes. Extracts the functions and classes of each file, hashes the normalized syntax trees and compares the resulting sets pairwise, printing the files whose definitions overlap and the similarity they share.\n\nUsage:\n    pysim\n\nExamples:\n    $ pysim Runs as a script (python pysim.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/pysim.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/pysim.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
