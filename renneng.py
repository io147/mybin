#!/data/data/com.termux/files/usr/bin/env python
'\nTranslate the non-English file and directory names of the current directory to English. Walks the tree bottom-up, translates every name that contains non-ASCII characters with Google Translate and renames the entry, adding a numeric suffix when the translated name already exists.\n\nUsage:\n    renneng\n\nExamples:\n    $ renneng Runs as a script (python renneng.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/renneng.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/renneng.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
