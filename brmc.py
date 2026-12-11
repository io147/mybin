#!/data/data/com.termux/files/usr/bin/env python
'\nStrip the docstrings from Python files while keeping the module docstrings. Removes the class and function docstrings with ast-driven source rewriting, validates that the result still parses and processes the tree in a pool.\n\nUsage:\n    brmc [paths ...]\n\nPositional arguments:\n    targets ... Files or directories to process (default: current directory, recursive).\n\nExamples:\n    $ brmc src/\n\nCommand-line script:\n    run python brmc.py or the brmc command.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/brmc.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/brmc.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
