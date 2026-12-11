#!/data/data/com.termux/files/usr/bin/env python
'\nSyntax-check C and C++ sources with clang in parallel. Runs clang -fsyntax-only for .c/.h/.inc files and clang++ -fsyntax-only for the C++ extensions, over the files on the command line or below the current directory, and prints one OK/error line per file from a spawn-based pool.\n\nUsage:\n    pycppcheck [files ...]\n\nExamples:\n    $ pycppcheck src/ Runs as a script (python pycppcheck.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/pycppcheck.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/pycppcheck.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
