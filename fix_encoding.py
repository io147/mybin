#!/data/data/com.termux/files/usr/bin/env python
'\nDetect the text file encodings and convert everything to UTF-8 with LF endings. Reads each text file through charset_normalizer/binaryornot, converts the non-UTF-8 content, normalises the CRLF line endings (--no-dos2unix keeps them), can strip the BOM and offers --dry-run, --backup, --preserve-mtime, include/exclude globs and a size limit.\n\nUsage:\n    fix_encoding [root] [-n] [-b] [--strip-bom] [-i GLOB] [-e GLOB]\n\nPositional arguments:\n    root\n\nOptions:\n    -n, --dry-run -b, --backup --no-dos2unix --strip-bom -a, --assume-encoding -c, --candidates -x, --exclude-dir -i, --include -e, --exclude -m, --max-size ... plus 3 more; run fix_encoding --help for the full list.\n\nExamples:\n    $ fix_encoding docs/ -n $ fix_encoding src/ -b\n\nCommand-line script:\n    run python fix_encoding.py or the fix_encoding command.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/fix_encoding.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/fix_encoding.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
