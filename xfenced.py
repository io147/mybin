#!/data/data/com.termux/files/usr/bin/env python
'\nExtract the Python fenced code blocks of Markdown files into ex01.py-style files. Reads the .md files given on the command line (or all of them in the current directory), matches the `python / `py fences and writes each block to a numbered script next to them.\n\nUsage:\n    xfenced [markdown files ...]\n\nExamples:\n    $ xfenced tutorial.md Runs as a script (python xfenced.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/xfenced.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/xfenced.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
