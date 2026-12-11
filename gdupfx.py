#!/data/data/com.termux/files/usr/bin/env python
"\nFast xxhash-based duplicate file finder. Pre-hashes the file heads, confirms with a 128 KB-chunked xxhash, keeps one copy per set and only deletes with the explicit -r; -l lists the duplicates and -b benchmarks xxhash against hashlib.\n\nUsage:\n    gdupfx [PATH] [-r] [-l] [-b]\n\nPositional arguments:\n    path Target directory path to search (defaults to current directory '.').\n\nOptions:\n    -r, --remove Explicit flag required to delete duplicate files. Keeps 1 original per set. -l, --list List all duplicate file paths found in detail. -b, --benchmark Run speed benchmark comparing xxHash against hashlib.\n\nExamples:\n    $ gdupfx ~/Downloads -l\n\nCommand-line script:\n    run python gdupfx.py or the gdupfx command.\n\n"
# Compatibility launcher: source relocated to filesystem_cleanup/gdupfx.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/gdupfx.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
