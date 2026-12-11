#!/data/data/com.termux/files/usr/bin/env python
'\nStrip comments from source files recursively (Python, shell, JS, TOML, Rust, Lua).\n\n'
# Compatibility launcher: source relocated to text_language_translation/strip_comments.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/strip_comments.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
