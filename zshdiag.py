#!/data/data/com.termux/files/usr/bin/env python
'\nDiagnose a zsh setup: duplicate aliases, functions and shadowed binaries. Collects the aliases and functions defined in ~/.zshrc, ~/.config/zsh.d and ~/.oh-my-zsh, lists the definitions that appear more than once with their source files and shows which commands are shadowed by other binaries on PATH.\n\nUsage:\n    zshdiag\n\nExamples:\n    $ zshdiag Runs as a script (python zshdiag.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/zshdiag.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/zshdiag.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
