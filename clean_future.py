#!/data/data/com.termux/files/usr/bin/env python
'\nRemove every from __future__ import ... statement from Python files.\n\nPerformance model ----------------- * from __future__ import ... always contains the bytes __future__, so a byte-substring test skips untouched files *before* decoding or parsing. On a clean tree this is the only per-file cost. * Files that pass the byte test are parsed with :mod:`ast` (not a regex), so every syntactic form is handled: single name, comma list, parenthesised / multi-line list, trailing comments, aliases. * Work is farmed out to a :class:`concurrent.futures.ProcessPoolExecutor`; each worker handles a batch of paths end-to-end.\n\nRequires Python 3.10+.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/clean_future.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/clean_future.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
