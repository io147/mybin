#!/data/data/com.termux/files/usr/bin/env python
'\ndiff_viewer.py - Save the diff between HEAD~N and HEAD as a .diff file,\nthen browse it in a colored, paged terminal viewer.\n\nRequires: pygit2 (pure Python bindings to libgit2; no `git` binary is invoked).\n'
# Compatibility launcher: source relocated to miscellaneous_review/diff-viewer.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/diff-viewer.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
