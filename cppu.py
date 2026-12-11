#!/data/data/com.termux/files/usr/bin/env python
'\nReformat C/C++/Java/JS/JSON files in place with clang-format. Runs clang-format -i --style=LLVM over the files named on the command line, or over the matching extensions below the current directory, in parallel, and reports the size change.\n\nUsage:\n    cppu [files ...]\n\nExamples:\n    $ cppu src/ Runs as a script (python cppu.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/cppu.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/cppu.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
