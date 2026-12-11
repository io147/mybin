#!/data/data/com.termux/files/usr/bin/env python
'\nCount the unique non-blank lines of text files, per extension. Walks the given paths (or the current directory), skips binaries by extension and counts the stripped lines that appear more than once, grouping the counts per file extension. --pool-method selects how the counting jobs are spread over the worker pool.\n\nUsage:\n    ltxt [paths ...] [--pool-method map|starmap|imap_unordered|apply_async]\n\nOptions:\n    --pool-method Multiprocessing pool method to use for line counting.\n\nExamples:\n    $ ltxt words/\n\nCommand-line script:\n    run python ltxt.py or the ltxt command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/ltxt.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/ltxt.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
