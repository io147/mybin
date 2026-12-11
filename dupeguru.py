#!/data/data/com.termux/files/usr/bin/env python
'\nFind the duplicate files and optionally delete them. Sizes the files, then hashes a 64 KB prefix and the full content in a pool, groups the identical ones and reports the space that could be freed; -a deletes the duplicates (dry run by default), -m sets the minimum size.\n\nUsage:\n    dupeguru [-a] [-m MIN_BYTES] [paths ...]\n\nPositional arguments:\n    paths ... Files or directories to scan (default: current directory)\n\nOptions:\n    -a, --apply Delete the duplicates (default: dry run) -m, --min-size Ignore files smaller than this many bytes (default: 1) -q, --quiet Suppress progress messages\n\nExamples:\n    $ dupeguru ~/Downloads $ dupeguru -a ~/Downloads\n\nCommand-line script:\n    run python dupeguru.py or the dupeguru command.\n\n'
# Compatibility launcher: source relocated to git_github/dupeguru.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/dupeguru.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
