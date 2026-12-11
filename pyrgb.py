#!/data/data/com.termux/files/usr/bin/env python
'\nBrowse the RGB/256-colour palette in an interactive terminal grid. Draws a paged grid of colour cells with their codes, let the arrow keys/page keys move around and prints the selected colour values; --demo cycles through the palette automatically.\n\nUsage:\n    pyrgb [--demo]\n\nExamples:\n    $ pyrgb Runs as a script (python pyrgb.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/pyrgb.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/pyrgb.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
