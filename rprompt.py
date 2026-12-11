#!/data/data/com.termux/files/usr/bin/env python
'\nSlim Python sources down for pasting into a prompt. Drops the comments and docstrings with :mod:`tokenize` and shortens the local variable names that only occur once, so the file keeps its structure while taking fewer tokens. Files are handled in parallel.\n\nUsage:\n    rprompt [paths ...]\n\nExamples:\n    $ rprompt script.py Rewrites the sources in place, so keep a copy before shrinking a file for a prompt.\n\n'
# Compatibility launcher: source relocated to text_language_translation/rprompt.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/rprompt.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
