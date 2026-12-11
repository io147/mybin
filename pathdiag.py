#!/data/data/com.termux/files/usr/bin/env python
'\nDiagnose the shell setup: PATH entries, executables, aliases and functions. Lists the entries of PATH with duplicate detection, hashes the executables it finds, and extracts the aliases and functions defined by the shell rc file (~/.bashrc by default). --fix-dedup rewrites the rc file without the repeated entries.\n\nUsage:\n    pathdiag [--fix-dedup] [--rc-file FILE] [--alias-file FILE] [--func-file FILE]\n\nOptions:\n    --fix-dedup Deduplicate PATH and update shell rc --rc-file Path to shell rc file --alias-file Path to aliases file --func-file Path to functions file\n\nExamples:\n    $ pathdiag --fix-dedup\n\nCommand-line script:\n    run python pathdiag.py or the pathdiag command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/pathdiag.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/pathdiag.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
