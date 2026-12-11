#!/data/data/com.termux/files/usr/bin/env python
'\nRename the non-ASCII file and directory names below the current directory to English. Walks the tree bottom-up, translates the stems with Google Translate and renames the entries, adding a numeric suffix when the translation collides with an existing name.\n\nUsage:\n    translate_noneng_filenames\n\nExamples:\n    $ translate_noneng_filenames Runs as a script (python translate_noneng_filenames.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/translate_noneng_filenames.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/translate_noneng_filenames.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
