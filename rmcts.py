#!/data/data/com.termux/files/usr/bin/env python
'\nRemove comments and docstrings from Python files in place using tree-sitter.\n\n'
# Compatibility launcher: source relocated to text_language_translation/rmcts.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/rmcts.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
