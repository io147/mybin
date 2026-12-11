#!/data/data/com.termux/files/usr/bin/env python
'\nList the added and removed paths of every reachable commit. Walks the history with git, collects the added and removed files per commit (the modified ones are ignored) and prints the report or writes it as JSON with --json.\n\nUsage:\n    report_git_files [repo] [--json]\n\nPositional arguments:\n    repo Repository directory (defaults to the current directory)\n\nOptions:\n    --json Write a JSON report, including commits with no added or removed paths\n\nExamples:\n    $ report_git_files . --json\n\nCommand-line script:\n    run python report_git_files.py or the report_git_files command.\n\n'
# Compatibility launcher: source relocated to git_github/report_git_files.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/report_git_files.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
