#!/data/data/com.termux/files/usr/bin/env python
"\nRecursively scan the current directory and remove: * .gitignore files * .github directories ...but ONLY when the folder containing them is NOT a git repository (i.e. it has no .git entry next to them). The user's home directory is exempt for .gitignore (~/.gitignore is preserved, since it's commonly used as a global gitignore). Prints the total space freed at the end.\n\nUsage:\n    python clean_gitignore_and_github.py # delete python clean_gitignore_and_github.py --dry-run # preview only\n\n"
# Compatibility launcher: source relocated to git_github/clean_gitignore_github.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/clean_gitignore_github.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
