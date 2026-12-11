#!/data/data/com.termux/files/usr/bin/env python
'\nPick a random font from /sdcard/font and set it as the Termux font. Chooses a .woff2 file larger than 400 KB without italic in its name, converts it with fontTools (the decompressed .ttf already lying next to it is reused) and installs it as ~/.termux/font.ttf.\n\nUsage:\n    random_font\n\nExamples:\n    $ random_font Runs as a script (python random_font.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/random_font.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/random_font.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
