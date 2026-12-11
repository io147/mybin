#!/data/data/com.termux/files/usr/bin/env python
'\nWrap the gh CLI so every invocation is logged. Finds the real gh binary, appends the command, the arguments, the exit status and the duration to a dated log file under ~/tmp/log/apps and passes the output through unchanged.\n\nUsage:\n    wrapper_gh [gh arguments ...]\n\nExamples:\n    $ wrapper_gh pr list Meant to shadow gh on PATH; keep the real binary reachable at the path it probes.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/wrapper_gh.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/wrapper_gh.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
