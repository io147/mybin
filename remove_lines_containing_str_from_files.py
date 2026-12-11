#!/data/data/com.termux/files/usr/bin/env python
"\nDelete the lines containing a string from many text files. Removes every line that contains the given substring (the last argument; the preceding arguments are the files, defaulting to all non-binary files below the current directory) and reports the lines removed per file plus the space freed. Work is spread over a process pool.\n\nUsage:\n    remove_lines_containing_str_from_files [files ...] STRING\n\nExamples:\n    $ remove_lines_containing_str_from_files src/ 'DEBUG' Runs as a script (python remove_lines_containing_str_from_files.py) in the directory it should act on; the module can also be imported.\n\n"
# Compatibility launcher: source relocated to system_cli_automation/remove_lines_containing_str_from_files.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/remove_lines_containing_str_from_files.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
