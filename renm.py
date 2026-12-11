#!/data/data/com.termux/files/usr/bin/env python
'\nRename the non-English file names below a directory to their English translation. Detects names that contain non-ASCII characters, translates the stem with deep_translator in a worker pool, resolves collisions and renames the files and directories (deepest paths first). --directory selects the root, --pool-method the multiprocessing style.\n\nUsage:\n    renm [--directory DIR] [--pool-method map|starmap|imap_unordered|apply_async]\n\nOptions:\n    --directory Directory to scan and rename. --pool-method Multiprocessing pool method to use for translation.\n\nExamples:\n    $ renm --directory ~/downloads\n\nCommand-line script:\n    run python renm.py or the renm command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/renm.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/renm.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
