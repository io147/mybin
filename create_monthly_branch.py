#!/data/data/com.termux/files/usr/bin/env python
'\nCreate and push a <month>_<year> branch in ~/bin. Builds the branch name from the current month, checks whether it exists locally or on the remote, and otherwise fetches, updates main, branches off it and pushes the new branch with upstream tracking before switching back to main.\n\nUsage:\n    create_monthly_branch\n\nExamples:\n    $ create_monthly_branch The repository path (~/bin) and base branch (main) are module constants; edit them for other layouts.\n\n'
# Compatibility launcher: source relocated to git_github/create_monthly_branch.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/create_monthly_branch.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
