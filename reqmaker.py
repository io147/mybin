#!/data/data/com.termux/files/usr/bin/env python
'\nWrite the missing pip dependencies to requirements.txt. Runs pip check, parses the requires X, which is not installed lines, resolves the names against the installed package list (cached for the day, --no-cache/--refresh-cache) and appends them to the requirements file, skipping the blacklisted packages.\n\nUsage:\n    reqmaker [--refresh-cache] [--no-cache]\n\nOptions:\n    --refresh-cache Force refresh the installed-packages cache. --no-cache Do not read or write the installed-packages cache.\n\nExamples:\n    $ reqmaker\n\nCommand-line script:\n    run python reqmaker.py or the reqmaker command.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/reqmaker.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/reqmaker.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
