#!/data/data/com.termux/files/usr/bin/env python
"\nStrip the comments and docstrings of Python files with LibCST. Rewrites each file without its comments and docstrings while preserving the shebangs, the # type: hints and the # fmt: markers, validates the syntax and processes the targets in a pool.\n\nUsage:\n    grmcst [paths ...]\n\nPositional arguments:\n    paths ... Target files or directories to process. Defaults to '.' if empty.\n\nExamples:\n    $ grmcst src/\n\nCommand-line script:\n    run python grmcst.py or the grmcst command.\n\n"
# Compatibility launcher: source relocated to text_language_translation/grmcst.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/grmcst.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
