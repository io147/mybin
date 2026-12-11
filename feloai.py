#!/data/data/com.termux/files/usr/bin/env python
"\nAsk the felo superagent for a script and save the reply as a dated log file. Runs felo-sa.mjs with the arguments given on the command line, writes a header with the prompt and a footer with the elapsed time around the returned text and stores everything under ~/tmp/apps as a timestamped Markdown file.\n\nUsage:\n    feloai PROMPT\n\nExamples:\n    $ feloai 'write a python script that renames files' Runs as a script (python feloai.py) in the directory it should act on; the module can also be imported.\n\n"
# Compatibility launcher: source relocated to system_cli_automation/feloai.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/feloai.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
