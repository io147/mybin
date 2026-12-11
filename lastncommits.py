#!/data/data/com.termux/files/usr/bin/env python
'\nList the files that were added during the last N commits. Runs git log -n N --name-status --diff-filter=A in the current repository, skips symlinks and prints the paths of the created files.\n\nUsage:\n    lastncommits N\n\nExamples:\n    $ lastncommits 10 Runs as a script (python lastncommits.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to git_github/lastncommits.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/lastncommits.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
