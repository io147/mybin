#!/data/data/com.termux/files/usr/bin/env python
'\nReplace symlinks with copies of the files they point to. Walks the given paths, copies the target content over each symlink (preserving metadata), logs the replacements to replaced.txt and the failures to errors.txt, and processes the tree in parallel.\n\nUsage:\n    replace_symlink_with_orig [paths ...]\n\nExamples:\n    $ replace_symlink_with_orig ./bin Runs as a script (python replace_symlink_with_orig.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/replace_symlink_with_orig.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/replace_symlink_with_orig.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
