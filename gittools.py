#!/data/data/com.termux/files/usr/bin/env python
'Multi-purpose git automation toolkit.\n\nArgparse app with repo/history/stage/log/crypt subcommands for scanning and pulling many repositories, rewriting or pruning history, staging deletions and squashes, exporting logs and encrypting paths with age.\n'
# Compatibility launcher: source relocated to git_github/gittools.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/gittools.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
