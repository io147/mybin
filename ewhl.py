#!/data/data/com.termux/files/usr/bin/env python
"\nMove the empty wheels (only dist-info, no code) into a subdirectory. Opens each .whl, checks whether it holds any .py or .so member and moves the code-less ones into empty_wheels (-d renames it), printing each move.\n\nUsage:\n    ewhl [directory] [-d DEST]\n\nPositional arguments:\n    directory Directory containing .whl files (default: current directory)\n\nOptions:\n    -d, --dest Destination subdirectory name (default: 'empty_wheels') -v, --verbose Show detailed output\n\nExamples:\n    $ ewhl ~/wheels\n\nCommand-line script:\n    run python ewhl.py or the ewhl command.\n\n"
# Compatibility launcher: source relocated to filesystem_cleanup/ewhl.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/ewhl.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
