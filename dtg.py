#!/data/data/com.termux/files/usr/bin/env python
'\nTranslate the comments, docstrings and print statements of Python files in place. Collects the translatable strings with tokenize/ast, batches them through deep_translator (or another backend), applies the replacements, keeps a .translation_state.json for the resume and works through the files concurrently.\n\nUsage:\n    dtg [paths ...] [-b BACKEND]\n\nPositional arguments:\n    inputs ... Files or directories to process (default: current directory)\n\nOptions:\n    -b, --backend Translation backend (default: deep_translator)\n\nExamples:\n    $ dtg src/ -b deep_translator\n\nCommand-line script:\n    run python dtg.py or the dtg command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/dtg.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/dtg.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
