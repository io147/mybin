#!/data/data/com.termux/files/usr/bin/env python
'Create, push and maintain GitHub repositories from the command line.\n\nTyper CLI with create/push/status/config commands. Uses the gh CLI when available and falls back to the REST API with a token from --token or an env file.\n'
# Compatibility launcher: source relocated to git_github/ghrepo.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/ghrepo.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
