#!/data/data/com.termux/files/usr/bin/env python
'\nBuild the C, C++ and Cython sources of a directory in parallel. Compiles each .c/.cpp/.cc/.cxx file with clang/clang++ (--cflags passes extra flags, --strip strips the binaries), the cythonize subcommand builds the .pyx modules and the jobs run in a thread pool with a 60-second timeout.\n\nUsage:\n    c_build_tool [build] [--strip] [--cflags FLAGS] [paths ...] | c_build_tool cythonize\n\nPositional arguments:\n    paths ... Files or dirs (default: current dir)\n\nOptions:\n    --strip Strip each binary after compiling --cflags Extra compiler flags, e.g. --cflags="-O2 -Wall"\n\nExamples:\n    $ c_build_tool --cflags \'-O2 -Wall\' src/\n\nCommand-line script:\n    run python c_build_tool.py or the c_build_tool command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/c_build_tool.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/c_build_tool.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
