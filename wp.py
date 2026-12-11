#!/data/data/com.termux/files/usr/bin/env python
'\nRun `wheel pack` on one or more directories and remove each on success.\n\nUsage:\n    script.py DIR [DIR ...] script.py -a [OPTIONS] Features -------- * Safety: --dry-run, --keep, --no-verify, --trash, --fail-fast, --max-delete * Selection: --skip-hidden, --include, --exclude, --min-size, --max-size, --skip-symlinks (all in -a mode) * Sorting: --sort {size,name,mtime}, --reverse (in -a mode) * Output: -v/-q, --log, --report (JSON) * Robust: --state-file (resume), --skip-existing, Ctrl-C friendly * Passthru: --dest, --build-number, --wheel-arg\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/wp.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/wp.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
