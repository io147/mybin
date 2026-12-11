#!/data/data/com.termux/files/usr/bin/env python
'\nClone the GitHub repositories named in a file, skipping large or unwanted ones. Reads one owner/repo per line from the file given on the command line, looks up each repository size through the GitHub API (cached for a week in repo_sizes.json) and clones only the repositories no larger than 5 MB. Names containing django, flask, torch, tensor, llm or mcp are skipped. A GITHUB_TOKEN in ~/.env raises the API rate limit.\n\nUsage:\n    autoclone REPOS_FILE\n\nExamples:\n    $ autoclone repos.txt Runs as a script (python autoclone.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to git_github/autoclone.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/autoclone.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
