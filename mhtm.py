#!/data/data/com.termux/files/usr/bin/env python
'\nMinify the HTML files of a tree in place. Runs the minify-html backend on each .html file after validating the markup, writes the result back and processes the files with the chosen pool method (--pool-method).\n\nUsage:\n    mhtm [paths ...] [-b BACKEND] [--pool-method MAP]\n\nPositional arguments:\n    paths ... Files or directories to process. Defaults to the current directory, recursively.\n\nOptions:\n    -b, --backend --pool-method\n\nExamples:\n    $ mhtm dist/\n\nCommand-line script:\n    run python mhtm.py or the mhtm command.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/mhtm.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/mhtm.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
