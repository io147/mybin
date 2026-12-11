#!/data/data/com.termux/files/usr/bin/env python
"\nEvaluate arithmetic expressions, either from the command line or in a Textual TUI. With arguments the expression is evaluated once and printed (the exit status reports success); called without arguments a small full-screen calculator opens with the same parser behind its buttons.\n\nUsage:\n    calc [EXPRESSION ...]\n\nExamples:\n    $ calc '(3 + 4) * 2' $ calc Runs as a script (python calc.py) in the directory it should act on; the module can also be imported.\n\n"
# Compatibility launcher: source relocated to system_cli_automation/calc.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/calc.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
