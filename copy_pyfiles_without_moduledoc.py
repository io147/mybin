#!/data/data/com.termux/files/usr/bin/env python
'\nMove the Python files that lack a module docstring out of the current directory. Checks whether each top-level .py file starts with a docstring (scripts with a shebang count as undocumented) and moves the undocumented ones to ~/tmp/notannotated.\n\nUsage:\n    copy_pyfiles_without_moduledoc\n\nExamples:\n    $ copy_pyfiles_without_moduledoc Run from the directory to inspect; files are moved, not copied, despite the name.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/copy_pyfiles_without_moduledoc.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/copy_pyfiles_without_moduledoc.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
