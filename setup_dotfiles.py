#!/data/data/com.termux/files/usr/bin/env python
'\nTurn $HOME into an age-encrypted bare dotfiles repository. Installs nothing but verifies the required tools (git, age, git-age-crypt), creates an age key pair, writes the git-age-filter clean/smudge filter, the .gitattributes and .gitignore rules and initialises a bare ~/dotfiles.git with the $HOME work tree.\n\nUsage:\n    setup_dotfiles\n\nExamples:\n    $ setup_dotfiles Runs as a script (python setup_dotfiles.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to git_github/setup_dotfiles.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/setup_dotfiles.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
