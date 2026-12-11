#!/data/data/com.termux/files/usr/bin/env python
'\nRestore the real names of batch-renamed wheel files. Reads the METADATA and WHEEL files inside each .whl, reconstructs the name-version-python-abi-platform name from the tags and renames the file accordingly; it is a dry run unless --apply is given, and the originals are backed up in whl_backup.\n\nUsage:\n    fixwhlnames [directory] [--apply] [--info-only]\n\nPositional arguments:\n    directory Directory containing .whl files (default: current directory)\n\nOptions:\n    --apply, -a Actually rename files (dry run by default) --no-backup, -b Skip creating backups (backups are created by default) --info-only, -i Only show extracted info without renaming\n\nExamples:\n    $ fixwhlnames ~/wheels --info-only\n\nCommand-line script:\n    run python fixwhlnames.py or the fixwhlnames command.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/fixwhlnames.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/fixwhlnames.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
