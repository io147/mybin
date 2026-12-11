#!/data/data/com.termux/files/usr/bin/env python
'\nCreate a GitHub repository from the current folder and push it. Reads the token from ~/.env, copies ~/.gitignore, initialises the repository if needed, creates it through the REST API (-p for private) and commits and pushes the current branch; -y/-f skip the confirmations.\n\nUsage:\n    nr [-n NAME] [-p] [-d DESCRIPTION] [-m MESSAGE] [-y]\n\nOptions:\n    -n, --name Repository name (default: current directory name) -p, --private Create as private repo (default: public) -d, --description Repository description -m, --message -y, --yes Assume yes to prompts (non-interactive). -f, --force Skip confirmation prompts (same as --yes). --no-gitignore Do not copy ~/.gitignore.\n\nExamples:\n    $ nr -n myproject -p -y\n\nCommand-line script:\n    run python nr.py or the nr command.\n\n'
# Compatibility launcher: source relocated to git_github/nr.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/nr.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
