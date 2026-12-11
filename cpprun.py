#!/data/data/com.termux/files/usr/bin/env python
'\nCompile a C or C++ source with clang and run the resulting binary. Picks clang/clang++ (falling back to gcc/g++) based on the extension, compiles with -Wall -Wextra -O2 and -std=c17/-std=c++17 into the temporary directory, makes the binary executable and runs it with the remaining arguments, forwarding stdin/stdout/stderr and the exit status.\n\nUsage:\n    cpprun SOURCE [args ...]\n\nExamples:\n    $ cpprun main.cpp < input.txt Runs as a script (python cpprun.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/cpprun.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/cpprun.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
