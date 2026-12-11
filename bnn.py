#!/data/data/com.termux/files/usr/bin/env python
'\nReplace the literal   sequences of text files with real newlines. Streams each text file in chunks (1 MB by default, -c changes it), replaces the escapes with line breaks through joblib in parallel and writes the result back with a per-file byte count.\n\nUsage:\n    bnn [paths ...] [-c CHUNK] [--include-binary]\n\nPositional arguments:\n    inputs ... Files or directories to process (default: current directory)\n\nOptions:\n    -c, --chunk-size Chunk size for streaming (default: 1M, e.g., 512K, 2M) --include-binary Process binary files (not recommended) -v, --verbose Show detailed logging\n\nExamples:\n    $ bnn dump.txt\n\nCommand-line script:\n    run python bnn.py or the bnn command.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/bnn.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/bnn.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
