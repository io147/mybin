#!/data/data/com.termux/files/usr/bin/env python
'\nTurn a one-item-per-line file into a Python set literal and copy it to the clipboard. Quotes each line (choosing the quote character that does not clash with the content) and writes {"a", "b", ...} back to the file, then sends the text to termux-clipboard-set when that command is available.\n\nUsage:\n    f2l FILE\n\nExamples:\n    $ f2l words.txt Runs as a script (python f2l.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/f2l.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/f2l.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
