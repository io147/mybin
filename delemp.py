#!/data/data/com.termux/files/usr/bin/env python
'\nRemove the blank lines from text files recursively and in parallel. Deletes the empty lines (-s also the whitespace-only ones) from the given paths, skips the binaries with a short report, prints per-file and summary statistics and supports --no-color.\n\nUsage:\n    delemp [-s] [paths ...]\n\nPositional arguments:\n    paths ... Files and/or directories to process (default: current directory)\n\nOptions:\n    -s, --space Also remove lines containing only whitespace --show-binary Show all skipped binary files instead of just first 5 --no-color Disable ANSI color codes\n\nExamples:\n    $ delemp -s docs/\n\nCommand-line script:\n    run python delemp.py or the delemp command.\n\n'
# Compatibility launcher: source relocated to git_github/delemp.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/delemp.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
