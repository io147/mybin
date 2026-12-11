#!/data/data/com.termux/files/usr/bin/env python
'\nShuffle the lines of a text file with several strategies. --methods selects the shuffles (regular, the three-pass fisher-yates style variant, and a weighted shuffle), --repeats runs several passes and --test measures how random the output is. Large files are handled through an mmap of the line offsets.\n\nUsage:\n    pyshuf INPUT [-o OUTPUT] [--methods LIST] [--repeats N] [--test]\n\nPositional arguments:\n    input_file\n\nOptions:\n    -o, --output -r, --repeats -t, --test -m, --methods\n\nExamples:\n    $ pyshuf words.txt -o shuffled.txt\n\nCommand-line script:\n    run python pyshuf.py or the pyshuf command.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/pyshuf.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/pyshuf.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
