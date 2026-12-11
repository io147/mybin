#!/data/data/com.termux/files/usr/bin/env python
'\nDetect the non-English content of text files recursively. Checks the lines with the langdetect backend (confidence 0.85 by default), filters by length and extension, writes the findings to noneng.txt or -o and processes the tree with a pool and a per-file progress report.\n\nUsage:\n    noneng_langdet [directory] [-c CONFIDENCE] [-o noneng.txt]\n\nPositional arguments:\n    directory Root directory to scan (default: current directory)\n\nOptions:\n    --confidence, -c --output, -o Output file path (default: noneng.txt) --min-length --extensions Additional file extensions to scan --verbose, -v Show detailed progress for each file\n\nExamples:\n    $ noneng_langdet docs/ -c 0.9 -o report.txt\n\nCommand-line script:\n    run python noneng_langdet.py or the noneng_langdet command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/noneng_langdet.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/noneng_langdet.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
