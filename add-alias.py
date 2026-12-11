#!/data/data/com.termux/files/usr/bin/env python
'Add a sorted alias to ~/.config/zsh.d/aliases.zsh.'
# Compatibility launcher: source relocated to miscellaneous_review/add-alias.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/add-alias.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
