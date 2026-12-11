#!/data/data/com.termux/files/usr/bin/env python
"\nMove the empty wheels aside, flagging the ones already installed. Detects the .whl files without code members, extracts their name and version, checks whether the package is installed (pip show and the import location), prompts before moving and offers --auto-move-all and --no-install-check.\n\nUsage:\n    ewhl2 [directory] [-d DEST] [--auto-move-all]\n\nPositional arguments:\n    directory Directory containing .whl files (default: current directory)\n\nOptions:\n    -d, --dest Destination subdirectory name (default: 'empty_wheels') --no-install-check Skip checking installed packages --auto-move-all Automatically move all empty wheels without prompting\n\nExamples:\n    $ ewhl2 ~/wheels --auto-move-all\n\nCommand-line script:\n    run python ewhl2.py or the ewhl2 command.\n\n"
# Compatibility launcher: source relocated to python_dev_packaging/ewhl2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/ewhl2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
