#!/data/data/com.termux/files/usr/bin/env python
'\nBrowse the module docstrings of a directory in a paged Markdown view. Extracts the docstring of each .py file with ast, renders the documents with rich and pages through them with the space/arrow keys, n/p for the next or previous file and q to quit.\n\nUsage:\n    dostring_browser [directory]\n\nPositional arguments:\n    directory Directory to scan for .py files (default: current directory)\n\nExamples:\n    $ dostring_browser ~/bin\n\nCommand-line script:\n    run python dostring_browser.py or the dostring_browser command.\n\n'
# Compatibility launcher: source relocated to web_network_download/dostring_browser.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/dostring_browser.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
