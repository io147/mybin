#!/data/data/com.termux/files/usr/bin/env python
'Rename README files to match their parent directory.\n\nStrips any trailing version suffix from the parent folder name and renames each README to <folder>.<suffix>; reports renamed/unchanged/exists.\n'
# Compatibility launcher: source relocated to filesystem_cleanup/readme_renamer.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/readme_renamer.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
