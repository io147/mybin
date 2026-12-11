#!/data/data/com.termux/files/usr/bin/env python
'\nA small Textual-based text editor with readline tab completion. Opens the file given on the command line (or an empty buffer), provides quit, save and save-as actions plus a key binding list, and hooks readline with rlcompleter for the completion popup.\n\nUsage:\n    mynano [FILE]\n\nExamples:\n    $ mynano notes.txt Runs as a script (python mynano.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/mynano.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/mynano.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
