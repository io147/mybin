#!/data/data/com.termux/files/usr/bin/env python
'\nRename Persian file names below the current directory to Finglish (Latin script). Maps the Persian letters to their usual Latin transliterations, normalises the result with Unicode NFKD and renames the files that contain non-ASCII characters.\n\nUsage:\n    finglish\n\nExamples:\n    $ finglish Runs as a script (python finglish.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/finglish.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/finglish.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
