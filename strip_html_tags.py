#!/data/data/com.termux/files/usr/bin/env python
'\nExtract the plain text of HTML files. Parses the markup with :mod:`html.parser`, drops the scripts, styles and head content, turns the block-level tags into line breaks and writes the extracted text back or to the chosen output, processing whole trees in parallel.\n\nUsage:\n    strip_html_tags [paths ...]\n\nExamples:\n    $ strip_html_tags pages/ Runs as a script (python strip_html_tags.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/strip_html_tags.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/strip_html_tags.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
