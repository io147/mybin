#!/data/data/com.termux/files/usr/bin/env python
'\nRemove the functions of the targets that already exist in a reference file. Hashes the normalized bodies of the reference functions, deletes the top-level definitions with the same hash from the target files (-a applies, the default is a dry run) and processes the tree in a pool.\n\nUsage:\n    remove_duplicate_functions REFERENCE.py [inputs ...] [-a]\n\nPositional arguments:\n    reference Reference file (functions to keep) inputs ... Target files/directories (default: .)\n\nOptions:\n    -a, --apply Apply changes (default: dry-run)\n\nExamples:\n    $ remove_duplicate_functions utils.py src/ -a\n\nCommand-line script:\n    run python remove_duplicate_functions.py or the remove_duplicate_functions command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/remove_duplicate_functions.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/remove_duplicate_functions.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
