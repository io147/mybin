#!/data/data/com.termux/files/usr/bin/env python
'\nRemove .github folders and .gitignore files from a directory that is not a git repository. Aborts when the current directory is a repository, otherwise it walks the tree and deletes leftover git metadata files and folders, reporting every removal.\n\nUsage:\n    dj2\n\nExamples:\n    $ cd archived_project && dj2 Runs as a script (python dj2.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to git_github/dj2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/dj2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
