#!/data/data/com.termux/files/usr/bin/env python
'\nInspect and modify Python imports.\n\nThe find-py2 command also requires rapidfuzz, tree-sitter and tree-sitter-python. Run python import_tools.py --help for commands. Autofixes are heuristic: review the diff and use version control before modifying a project.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/importtools.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/importtools.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
