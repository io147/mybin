#!/data/data/com.termux/files/usr/bin/env python
'\nReinstall the pure-Python packages, or the packages of a list. Collects the installed pure-Python distributions (or parses -f package file), processes them in batches of ten and reinstalls each with pip --force-reinstall --no-deps, reporting the failures.\n\nUsage:\n    pip_reinstaller [-f requirements.txt]\n\nOptions:\n    -f, --file Path to a package list file (e.g., requirements.txt)\n\nExamples:\n    $ pip_reinstaller -f requirements.txt\n\nCommand-line script:\n    run python pip_reinstaller.py or the pip_reinstaller command.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/pip_reinstaller.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/pip_reinstaller.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
