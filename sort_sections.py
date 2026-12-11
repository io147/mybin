#!/data/data/com.termux/files/usr/bin/env python
'\nSort and merge sections in TOML/gitconfig-like config files.\n\nSections are the names inside [...] (section names). Duplicate sections are merged; when the same key has different values, the user is prompted to either keep one value or rename the duplicate section (so both survive).\n\nUsage:\n    python3 sort_config.py <config-file> The file is updated in place.\n\n'
# Compatibility launcher: source relocated to git_github/sort_sections.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/sort_sections.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
