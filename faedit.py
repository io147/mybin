#!/data/data/com.termux/files/usr/bin/env python
'\nEdit Persian text with a live faprint preview. Opens the file in urwid, curses, prompt_toolkit or textual (-b), shows the reshaped Persian rendering of the lines around the cursor and saves and quits with Ctrl+Q.\n\nUsage:\n    faedit FILE [-b urwid|curses|prompt_toolkit|textual]\n\nPositional arguments:\n    file\n\nOptions:\n    -b, --backend\n\nExamples:\n    $ faedit notes.txt -b textual\n\nCommand-line script:\n    run python faedit.py or the faedit command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/faedit.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/faedit.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
