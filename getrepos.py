#!/data/data/com.termux/files/usr/bin/env python
"\nRetrieve public GitHub repositories for a user via the GitHub REST API.\n\nUsage:\n    python github_repos.py <github_username>\n\nResults (repository names, one per line) are written to '<username>.txt'\nin the current working directory.\n\nEnvironment:\n    GITHUB_TOKEN (optional) - a personal access token, can be set in a .env file\n"
# Compatibility launcher: source relocated to git_github/getrepos.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/getrepos.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
