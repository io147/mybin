#!/data/data/com.termux/files/usr/bin/env python
'\nRestore every file that was ever deleted in the repository history. Reads git log --diff-filter=D to find the deletions and the commit that removed each file, checks out the version from the parent commit, stages it and finally commits everything with the message removed files.\n\nUsage:\n    restore_all_historical_deletions\n\nExamples:\n    $ restore_all_historical_deletions Runs as a script (python restore_all_historical_deletions.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to git_github/restore_all_historical_deletions.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/restore_all_historical_deletions.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
