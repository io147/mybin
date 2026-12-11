#!/data/data/com.termux/files/usr/bin/env python
'\nRemove the if [ $(...) -ne 0 ]; then exit 1; fi root checks from shell scripts. Scans the executable or #!-shell files below the current directory and deletes the matching guard blocks (typically the must run as root checks) with a regular expression, rewriting only the files that changed.\n\nUsage:\n    noroot\n\nExamples:\n    $ noroot Runs as a script (python noroot.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/noroot.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/noroot.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
