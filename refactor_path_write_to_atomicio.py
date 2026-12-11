#!/data/data/com.termux/files/usr/bin/env python
"Rewrite direct file writes to dh.atomic_write calls.\n\nlibcst-based codemod that finds path.write_text/open(...,'w')-style writes and replaces them with atomic_write, adding the import; designed for large in-place rollouts with preview.\n"
# Compatibility launcher: source relocated to filesystem_cleanup/refactor_path_write_to_atomicio.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/refactor_path_write_to_atomicio.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
