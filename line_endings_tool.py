#!/data/data/com.termux/files/usr/bin/env python
'\nNormalize line endings in text files (CRLF -> LF, or LF -> CRLF). Analysis / deduplication ------------------------ dostounix.py (hand-rolled CRLF->LF) and pydos2unix.py (the third-party dos2unix package) are the same converter; the stdlib byte replacement below covers both, so no dependency remains. Binary files (private dh.is_binary before) are skipped by a NUL-byte sniff on the first 8 KiB. --to dos is the inverse conversion, exposed for symmetry. Examples -------- python3 line_endings_tool.py convert . --dry-run python3 line_endings_tool.py convert notes.txt src/ python3 line_endings_tool.py convert . --to dos -q\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/line_endings_tool.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/line_endings_tool.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
