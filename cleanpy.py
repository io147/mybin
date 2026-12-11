#!/data/data/com.termux/files/usr/bin/env python
'\nRemove the comments and docstrings of Python files recursively. Uses LibCST to delete the comments and the class/function docstrings while preserving the shebangs, the # fmt/# type markers and the module docstrings (-r removes those too), and processes the tree with eight workers.\n\nUsage:\n    cleanpy [-r] [paths ...]\n\nPositional arguments:\n    paths ... Files and/or directories to process (default: current directory)\n\nOptions:\n    -r, --remove-module-docstring Remove module-level docstrings too\n\nExamples:\n    $ cleanpy src/\n\nCommand-line script:\n    run python cleanpy.py or the cleanpy command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/cleanpy.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/cleanpy.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
