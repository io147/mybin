#!/data/data/com.termux/files/usr/bin/env python
'\nFind and optionally remove the duplicate functions of a Python file. Compares the normalized function bodies with ast, prints each duplicate group and with -r asks which definition to keep before deleting the others (--backup keeps a copy).\n\nUsage:\n    dedupfunc FILE.py [-r] [--backup]\n\nPositional arguments:\n    file Python file to analyze\n\nOptions:\n    -r, --remove Remove duplicate functions with user confirmation --backup Create a backup before removing (implies -r)\n\nExamples:\n    $ dedupfunc module.py\n\nCommand-line script:\n    run python dedupfunc.py or the dedupfunc command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/dedupfunc.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/dedupfunc.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
