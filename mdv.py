#!/data/data/com.termux/files/usr/bin/env python
'\nView a Markdown file in the terminal, page by page. Renders the Markdown with rich and pages through it with the space/arrow keys, quitting with q.\n\nUsage:\n    mdv [FILE.md]\n\nPositional arguments:\n    file Path to a Markdown file (default: README.md)\n\nExamples:\n    $ mdv README.md\n\nCommand-line script:\n    run python mdv.py or the mdv command.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/mdv.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/mdv.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
