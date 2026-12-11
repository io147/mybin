#!/data/data/com.termux/files/usr/bin/env python
'\nSyntax-check C and C++ sources and headers with the compiler. Chooses gcc or g++ by suffix, runs -fsyntax-only on each file of the tree (or of the given paths) in a process pool and prints the files that fail.\n\nUsage:\n    validate_cpp_syntax [paths ...]\n\nExamples:\n    $ validate_cpp_syntax src/ Runs as a script (python validate_cpp_syntax.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/validate_cpp_syntax.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/validate_cpp_syntax.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
