#!/data/data/com.termux/files/usr/bin/env python
'\nFormat shell scripts with shfmt in parallel. Formats the files given on the command line or, without arguments, every file below the current directory that either ends in .sh or starts with a shell shebang. Files that fail to format are listed and, with --move, copied into an error directory.\n\nUsage:\n    fmt_bash [options] [paths ...]\n\nPositional arguments:\n    paths ... Optional file(s) to format. A single file is formatted directly (no Pool); the file does not need a .sh extension. If omitted, shell files under CWD are used.\n\nOptions:\n    --pool-method Multiprocessing pool method to use for formatting (default: starmap). -m, --move\n\nExamples:\n    $ fmt_bash scripts/ $ fmt_bash setup.sh --move\n\nCommand-line script:\n    run python fmt_bash.py or the fmt_bash command.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/fmt_bash.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/fmt_bash.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
