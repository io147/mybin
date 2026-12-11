#!/data/data/com.termux/files/usr/bin/env python
'Sort a fuzzy-hash similarity JSON report by score, in place.\n\nLoads a {pairs: [...]} document (algorithm, file1, file2, similarity_score), sorts descending by score and writes it back to the same file.\n'
# Compatibility launcher: source relocated to git_github/sortsimz.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/sortsimz.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
