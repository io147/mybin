#!/data/data/com.termux/files/usr/bin/env python
'\nReduce a pip freeze file to the bare package names. Drops the version pins, the comments, the URLs and the VCS requirements, deduplicates what is left and overwrites the file with one name per line.\n\nUsage:\n    clean_version requirements.txt\n\nPositional arguments:\n    file Pip freeze output file\n\nExamples:\n    $ clean_version freeze.txt\n\nCommand-line script:\n    run python clean_version.py or the clean_version command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/clean_version.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/clean_version.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
