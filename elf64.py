#!/data/data/com.termux/files/usr/bin/env python
'\nRecursively find the 64-bit ELF binaries of a directory. Parses the ELF headers with pyelftools, prints each 64-bit binary with its type, machine, entry point and section summary and with -r deletes the matches; -L follows the symlinks.\n\nUsage:\n    elf64 DIRECTORY [-r] [-L]\n\nPositional arguments:\n    directory Directory to scan\n\nOptions:\n    -r, --remove Delete each 64-bit ELF binary that is found -L, --follow-symlinks Follow symlinks during traversal\n\nExamples:\n    $ elf64 ./lib\n\nCommand-line script:\n    run python elf64.py or the elf64 command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/elf64.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/elf64.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
