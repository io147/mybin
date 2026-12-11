#!/data/data/com.termux/files/usr/bin/env python
'Report Python file names that appear more than once across ~/bin and ~/.local/bin.'
# Compatibility launcher: source relocated to git_github/lobin.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/lobin.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
