#!/data/data/com.termux/files/usr/bin/env python
'\nStrip the comments and docstrings of Python files with LibCST. Keeps the shebangs, the module docstrings and the pragma comments (# type:, # fmt:, # noqa), validates every result before writing and offers --dry-run, --verbose and a spawn-based pool over the given paths or the current tree.\n\nUsage:\n    felormc [--dry-run] [--verbose] [paths ...]\n\nPositional arguments:\n    paths ... Files or directories to process. Defaults to current directory (recursive).\n\nOptions:\n    --dry-run Report what would change without writing any files. --verbose Enable verbose (DEBUG-level) logging.\n\nExamples:\n    $ felormc --dry-run src/\n\nCommand-line script:\n    run python felormc.py or the felormc command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/felormc.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/felormc.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
