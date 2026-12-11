#!/data/data/com.termux/files/usr/bin/env python
'\nPrint the detected encoding of a file. Reads the raw bytes, asks chardet for a guess and falls back to charset_normalizer when the confidence is low; empty files report utf-8.\n\nUsage:\n    show_encodings FILE\n\nExamples:\n    $ show_encodings legacy.txt Runs as a script (python show_encodings.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to git_github/show_encodings.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/show_encodings.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
