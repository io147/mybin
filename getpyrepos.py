#!/data/data/com.termux/files/usr/bin/env python
"\nList the Python repositories of a GitHub user and save them as JSON. Queries the GitHub API for the user's repositories, keeps those written in Python and writes <user>_python_repos.json. Without an argument it walks the currently trending users and writes trending_github_python_users.json instead.\n\nUsage:\n    getpyrepos [USERNAME]\n\nExamples:\n    $ getpyrepos psf Runs as a script (python getpyrepos.py) in the directory it should act on; the module can also be imported.\n\n"
# Compatibility launcher: source relocated to git_github/getpyrepos.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/getpyrepos.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
