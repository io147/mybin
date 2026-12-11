#!/data/data/com.termux/files/usr/bin/env python
'\nClone a git repository, fetching submodules when it has any. Clones into the directory named after the repository (--recursive is added when the remote advertises submodules), reports the default branch and exits with the status of git clone.\n\nUsage:\n    gitclone URL [DESTINATION]\n\nExamples:\n    $ gitclone https://github.com/user/repo.git Runs as a script (python gitclone.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to git_github/gitclone.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/gitclone.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
