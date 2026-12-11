#!/data/data/com.termux/files/usr/bin/env python
'Bidirectional .sh <-> .zsh converter for Termux.\n\nSupports:\n- .sh and .zsh files\n- Extensionless scripts with a Bash/sh or Zsh shebang\n- Symlink retargeting\n- Git-tracked reference rewriting\n- zsh -n / bash -n syntax validation\n./shell_converter.py --check\n./shell_converter.py --apply\n./shell_converter.py -d sh2zsh --apply ./bin\n./shell_converter.py -d zsh2sh --apply ./bin\n'
# Compatibility launcher: source relocated to data_formats_databases/bash2zsh.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/bash2zsh.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
