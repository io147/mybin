#!/data/data/com.termux/files/usr/bin/env python
'\nReformat HTML files so every tag starts on its own line. Parses the document with tree-sitter HTML, re-emits the nodes one per line while keeping the text content, writes the files atomically (with a dry-run and a 50 MB size cap) and works through the tree in parallel.\n\nUsage:\n    htmlformat [--dry-run] [-v] [paths ...]\n\nPositional arguments:\n    paths ... Files or directories to process (default: current directory)\n\nOptions:\n    -v, --verbose Enable verbose logging --dry-run Show what would be done without modifying files\n\nExamples:\n    $ htmlformat --dry-run pages/\n\nCommand-line script:\n    run python htmlformat.py or the htmlformat command.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/htmlformat.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/htmlformat.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
