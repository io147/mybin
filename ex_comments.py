#!/data/data/com.termux/files/usr/bin/env python
'\nCollect the import statements of every Python file into per-folder imports.py files. Parses the tree below the current directory with tree-sitter, takes the import (and comment) statements of each module and writes them grouped by folder to output/<folder>/imports.py. Hidden folders and site-packages are skipped.\n\nUsage:\n    python ex_comments.py\n\nExamples:\n    $ python ex_comments.py Run as a script from the tree to scan.\n\n'
# Compatibility launcher: source relocated to text_language_translation/ex_comments.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/ex_comments.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
