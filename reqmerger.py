#!/data/data/com.termux/files/usr/bin/env python
'\nMerge the requirements.txt files of the top-level subdirectories. Reads every <subdir>/requirements.txt, merges the lines without duplicates into the root requirements.txt and with -r deletes the originals.\n\nUsage:\n    reqmerger [-r]\n\nOptions:\n    -r, --remove Remove original requirements.txt files after merging.\n\nExamples:\n    $ reqmerger -r\n\nCommand-line script:\n    run python reqmerger.py or the reqmerger command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/reqmerger.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/reqmerger.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
