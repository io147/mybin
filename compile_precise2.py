#!/data/data/com.termux/files/usr/bin/env python
'\nGenerate print-style.css: a print stylesheet with the fonts embedded as base64. Reads Inter-Regular.ttf, Inter-Bold.ttf, Inter-Italic.ttf, Inter-BoldItalic.ttf and JetBrainsMono-Regular.ttf from the current directory, turns each one into a @font-face rule with a data URI (falling back to the system fonts when a file is missing) and writes the complete CSS to print-style.css.\n\nUsage:\n    compile_precise2\n\nExamples:\n    $ compile_precise2 Runs as a script (python compile_precise2.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/compile_precise2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/compile_precise2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
