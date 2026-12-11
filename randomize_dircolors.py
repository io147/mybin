#!/data/data/com.termux/files/usr/bin/env python
'\nWrite a ~/.ls_colors file with a random true-colour for every file extension. Keeps a list of common extensions, picks a bright colour for each one, builds the LS_COLORS string with 24-bit codes and saves the shell snippet to /data/data/com.termux/files/home/.ls_colors for sourcing.\n\nUsage:\n    randomize_dircolors\n\nExamples:\n    $ randomize_dircolors Runs as a script (python randomize_dircolors.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/randomize_dircolors.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/randomize_dircolors.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
