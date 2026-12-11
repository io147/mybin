#!/data/data/com.termux/files/usr/bin/env python
'\nCommit the current directory and push it to GitHub with one command. Initializes a repository when needed, updates submodules, stages everything, commits with an Auto-commit: <timestamp> message and then pushes to the existing origin — creating a new public GitHub repository with gh repo create or forking the upstream when the current user does not own it.\n\nUsage:\n    gagc\n\nExamples:\n    $ gagc Runs as a script (python gagc.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to git_github/gagc.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/gagc.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
