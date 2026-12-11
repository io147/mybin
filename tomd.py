#!/data/data/com.termux/files/usr/bin/env python
'\nConvert HTML files to Markdown with readability. Extracts the main article with readability, converts it with markdownify and writes the .md next to the source, deleting the original HTML on success. Existing .md files are left alone and the tree is processed in parallel.\n\nUsage:\n    tomd [html files ...]\n\nExamples:\n    $ tomd saved_pages/ Runs as a script (python tomd.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/tomd.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/tomd.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
