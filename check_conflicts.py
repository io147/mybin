#!/data/data/com.termux/files/usr/bin/env python
"\nReport the local files whose names collide with stdlib modules or PyPI packages. Compares the .py file stems of a directory with the standard-library module names and the packages listed in /sdcard/data/pip.json (--installed-only limits it to the installed distributions), writes conflict_report.json and can rename the offenders with -a.\n\nUsage:\n    check_conflicts [-d DIR] [-a] [-i] [-o REPORT]\n\nOptions:\n    -a, --autofix Rename conflicting files by inserting '_N' before the extension -o, --output -d, --dir Directory to scan (default: current directory) -i, --installed-only Only report PyPI conflicts for packages installed in this interpreter (stdlib check is unaffected)\n\nExamples:\n    $ check_conflicts -d . -a\n\nCommand-line script:\n    run python check_conflicts.py or the check_conflicts command.\n\n"
# Compatibility launcher: source relocated to filesystem_cleanup/check_conflicts.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/check_conflicts.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
