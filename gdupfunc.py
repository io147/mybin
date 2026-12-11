#!/data/data/com.termux/files/usr/bin/env python
"\nDetect duplicate Python code in parallel using subinterpreters when available, with a process-pool fallback on earlier Python versions. Normalizes each file's AST (optionally alpha-renaming the variables, --disable-fuzzy turns that off), ignores the small nodes (--min-nodes), reports the duplicates and also writes an HTML report; --max-duplicates turns the run into a CI check.\n\nUsage:\n    gdupfunc [--dir DIR] [--min-nodes N] [--max-duplicates N]\n\nOptions:\n    --dir Root directory to scan recursively --disable-fuzzy Disable variable alpha-renaming matching --min-nodes Minimum AST node count threshold --max-duplicates Max duplicates allowed before exit failure\n\nExamples:\n    $ gdupfunc --dir src --max-duplicates 0\n\nCommand-line script:\n    run python gdupfunc.py or the gdupfunc command.\n\n"
# Compatibility launcher: source relocated to system_cli_automation/gdupfunc.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/gdupfunc.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
