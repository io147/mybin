#!/data/data/com.termux/files/usr/bin/env python
'\nPrint the family names of the given font files and rename them accordingly. Reads the name table with fontTools, picks the best family/subfamily combination, sanitises it into a file-name-safe string and renames the font file to <family>-<style>.ttf.\n\nUsage:\n    tell_font_name FONT [... ]\n\nExamples:\n    $ tell_font_name ~/fonts/*.ttf Runs as a script (python tell_font_name.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/tell_font_name.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/tell_font_name.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
