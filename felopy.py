#!/data/data/com.termux/files/usr/bin/env python
'\nRun the felo superagent query and save the returned code as a Python file. Calls the external felo command with the query and the timeout, extracts the fenced Python blocks of the output and writes them to ~/tmp/apps/felo_<timestamp>.py, printing the path.\n\nUsage:\n    felopy [--timeout SECONDS] QUERY ...\n\nPositional arguments:\n    query ... Query string to pass to felo superagent\n\nOptions:\n    --timeout Timeout in seconds for the felo command (default: 300)\n\nExamples:\n    $ felopy write a csv deduplicator Requires the felo CLI on PATH.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/felopy.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/felopy.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
