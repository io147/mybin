#!/data/data/com.termux/files/usr/bin/env python
'\nInteractive text-art generator for English and Arabic text. Reads text lines from the terminal, detects whether the script is Arabic or Latin and renders the characters as block art (large glyph maps for both scripts). clear clears the screen and quit/exit stops the loop.\n\nUsage:\n    mkart\n\nExamples:\n    $ mkart Runs as a script (python mkart.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/mkart.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/mkart.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
