#!/data/data/com.termux/files/usr/bin/env python
'\nExtract the main article of HTML pages as Markdown with trafilatura. Runs trafilatura.extract in Markdown mode with links, images and tables, falls back to html_to_markdown on the cleaned soup when nothing is extracted and writes the .md file next to the source; -r also removes the original HTML.\n\nUsage:\n    trafila [-r] [html files ...]\n\nExamples:\n    $ trafila -r pages/ Runs as a script (python trafila.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/trafila.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/trafila.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
