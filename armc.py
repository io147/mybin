#!/data/data/com.termux/files/usr/bin/env python
'\nRecursively strip the comments from Python files with tree-sitter. Removes the comment nodes (keeping the shebang), verifies with ast that the result still parses and no comment is left, and processes the files of the current directory or of the given paths in a pool, logging a per-file result.\n\nUsage:\n    armc [paths ...]\n\nPositional arguments:\n    paths ... Files or directories to scan (defaults to recursively checking current directory).\n\nExamples:\n    $ armc src/\n\nCommand-line script:\n    run python armc.py or the armc command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/armc.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/armc.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
