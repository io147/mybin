#!/data/data/com.termux/files/usr/bin/env python
'\nClone a GitHub repository through a pluggable backend. Accepts owner/repo, HTTPS or SSH identifiers, resolves the default branch and the size through the GitHub API (--token raises the rate limit), warns about the large repositories, can clone shallowly (-d) and initialises the submodules; --backend picks subprocess, Dulwich, GitPython, libgit2 or typer.\n\nUsage:\n    g1 REPOSITORY [-d] [--backend NAME] [--token TOKEN]\n\nPositional arguments:\n    repository_url Repository identifier or URL (owner/repo, HTTPS, or SSH).\n\nOptions:\n    --token GitHub personal access token (increases rate limit). -d, --depth Perform a shallow clone with depth 1. Without this flag the full history is cloned. -b, --backend\n\nExamples:\n    $ g1 psf/requests -d\n\nCommand-line script:\n    run python g1.py or the g1 command.\n\n'
# Compatibility launcher: source relocated to git_github/g1.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/g1.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
