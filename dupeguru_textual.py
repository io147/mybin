#!/data/data/com.termux/files/usr/bin/env python
'\nDuplicate-file finder with a Textual terminal interface. Hashes the files of a directory, groups the duplicates by hash with a filename-fuzzy score and shows them in a Textual results table with the scan progress, letting you inspect the candidates before acting.\n\nUsage:\n    dupeguru_textual [PATH]\n\nPositional arguments:\n    path Directory to scan (default: current directory)\n\nExamples:\n    $ dupeguru_textual ~/Pictures\n\nCommand-line script:\n    run python dupeguru_textual.py or the dupeguru_textual command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/dupeguru_textual.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/dupeguru_textual.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
