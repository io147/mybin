#!/data/data/com.termux/files/usr/bin/env python
'\nSync local-plugins.lua with actual plugin directories under ~/projects/lua\n- Removes entries whose `dir` no longer exists\n- Adds new directories found in the projects folder\n- Ensures every plugin has a `name` field\n- Phase 2: report plugins that also exist in LazyVim install path\n'
# Compatibility launcher: source relocated to miscellaneous_review/update_local_plugins.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/update_local_plugins.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
