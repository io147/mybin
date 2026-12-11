#!/data/data/com.termux/files/usr/bin/env python
'\nTranslate the non-English (mostly Chinese) lines of files in place. Detects the lines containing CJK or other non-ASCII text, translates them with googletrans or deep_translator (whichever is installed), rewrites the files and processes them in a worker pool with a progress report.\n\nUsage:\n    gtransline [paths ...] [--extensions .txt,.md] [--exclude PATH]\n\nPositional arguments:\n    files ... Files or directories to process\n\nOptions:\n    --extensions File extensions to process --batch-size Batch size for progress logging --exclude Paths to exclude\n\nExamples:\n    $ gtransline docs/ --extensions .md\n\nCommand-line script:\n    run python gtransline.py or the gtransline command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/gtransline.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/gtransline.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
