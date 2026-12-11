#!/data/data/com.termux/files/usr/bin/env python
'\nConsolidate the duplicated Python objects of a tree into utils.py. Hashes the top-level definitions (ast or tree-sitter, archives included), writes the repeated ones into utils.py and rewrites the sources with -m (import inserted, snippets removed) or only copies them with -c.\n\nUsage:\n    deduplicate_python [-m|-c] [paths ...]\n\nOptions:\n    -m, --move Move duplicate objects to utils.py and add imports -c, --copy Copy duplicate objects to utils.py without changing source files\n\nExamples:\n    $ deduplicate_python -c src/\n\nCommand-line script:\n    run python deduplicate_python.py or the deduplicate_python command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/deduplicate_python.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/deduplicate_python.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
