#!/data/data/com.termux/files/usr/bin/env python
'\nReport the files whose encoding is not UTF-8. Detects the encoding from the BOM or by decoding attempts, prints the non-UTF-8 files and with -a converts them to UTF-8 in place.\n\nUsage:\n    nonutf8 [-a] [paths ...]\n\nOptions:\n    -a, --apply Convert detected non-UTF-8 files to UTF-8 in place\n\nExamples:\n    $ nonutf8 -a docs/\n\nCommand-line script:\n    run python nonutf8.py or the nonutf8 command.\n\n'
# Compatibility launcher: source relocated to git_github/nonutf8.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/nonutf8.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
