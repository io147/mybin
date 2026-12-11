#!/data/data/com.termux/files/usr/bin/env python
'\nRename SVG font files after their <font id="..."> attribute. Reads each .svg file, extracts the font id, sanitises the characters that cannot appear in a file name and renames the file to <font-id>.svg, refusing to overwrite an existing target.\n\nUsage:\n    rename_svg_fonts [FILE.svg | DIRECTORY]\n\nExamples:\n    $ rename_svg_fonts fonts/ Runs as a script (python rename_svg_fonts.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/rename_svg_fonts.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/rename_svg_fonts.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
