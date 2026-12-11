#!/data/data/com.termux/files/usr/bin/env python
'\nSwap import re for import regex as re across a tree. Walks the Python files and rewrites the import lines (-r reverses it, dropping the regex alias back to re), reporting each file it touched from a process pool.\n\nUsage:\n    re2regex [-r] [--pool-method MAP]\n\nOptions:\n    -r, --reverse Reverse the replacement (regex as re -> re) --pool-method Multiprocessing pool method to use for updates.\n\nExamples:\n    $ re2regex $ re2regex -r\n\nCommand-line script:\n    run python re2regex.py or the re2regex command.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/re2regex.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/re2regex.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
