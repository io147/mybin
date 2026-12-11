#!/data/data/com.termux/files/usr/bin/env python
'\nGroup the subdirectories of the current directory into N similarly sized parts. Measures each subdirectory, sorts them by size, packs them greedily into -n balanced group_* folders and moves them there, printing the resulting distribution.\n\nUsage:\n    group_by_size [-n PARTS]\n\nOptions:\n    -n, --parts Number of parts/groups to create (default: 3)\n\nExamples:\n    $ group_by_size -n 4\n\nCommand-line script:\n    run python group_by_size.py or the group_by_size command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/group_by_size.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/group_by_size.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
