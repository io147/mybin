#!/data/data/com.termux/files/usr/bin/env python
'\nDelete junk files from directories that are not under version control. Reads extra junk names from /sdcard/data/junk, combines them with the built-in suffix list (.pyc, .tmp, .log, .bak, .exe, .dll ...) and removes matching files and caches. Git metadata (.gitignore, .gitkeep, .github) is preserved and nothing is touched inside a repository unless the rules allow it.\n\nUsage:\n    dj [paths ...]\n\nExamples:\n    $ dj ~/tmp Runs as a script (python dj.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to git_github/dj.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/dj.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
