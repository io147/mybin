#!/data/data/com.termux/files/usr/bin/env python
'\nRefactor the camelCase identifiers of a Python tree to snake_case. Collects the symbols with LibCST, rewrites the functions, classes, variables and parameters (--targets), can also rename the .py files, caches the work, snapshots an undo file and offers --undo, --dry-run, --diff and --exclude.\n\nUsage:\n    camel2snake [options] [paths ...]\n\nPositional arguments:\n    paths ...\n\nOptions:\n    --targets --dry-run --diff --no-cache --no-undo --undo Restore from undo file and exit --rename-modules Rename camelCase .py filenames --cache-file --undo-file --exclude Regex to exclude paths\n\nExamples:\n    $ camel2snake --diff pkg/\n\nCommand-line script:\n    run python camel2snake.py or the camel2snake command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/camel2snake.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/camel2snake.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
