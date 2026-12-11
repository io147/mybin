#!/data/data/com.termux/files/usr/bin/env python
'\nDetect and add the if __name__ == "__main__": guards. The check subcommand reports the files without a guard and fix adds one by moving the top-level code into main() (--method ast) or by appending the guard (--method regex); --dry-run and --exclude are available.\n\nUsage:\n    main_guard_tool {check,fix} [-m ast|regex] [--dry-run] [paths ...]\n\nPositional arguments:\n    paths ... Files or directories (default: current dir)\n\nOptions:\n    -m, --method Fix method (default: ast) --dry-run Preview changes without modifying files --exclude Extra directories to exclude\n\nExamples:\n    $ main_guard_tool check src/ $ main_guard_tool fix --dry-run src/\n\nCommand-line script:\n    run python main_guard_tool.py or the main_guard_tool command.\n\n'
# Compatibility launcher: source relocated to git_github/main_guard_tool.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/main_guard_tool.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
