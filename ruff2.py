#!/data/data/com.termux/files/usr/bin/env python
'\nRuff wrapper that adds support for extensionless files.\n\nRuff natively only processes files with known extensions (like .py, .pyi).\nThis wrapper detects extensionless files that look like Python source\n(e.g. scripts with a shebang, or files ruff would otherwise skip) and\npasses them to ruff via --stdin-filename so ruff treats them as Python.\n\nUsage:\n    Just call this script instead of `ruff`. All args are forwarded.\n\n    ruff-wrapper check .\n    ruff-wrapper format .\n    ruff-wrapper check --fix .\n'
# Compatibility launcher: source relocated to miscellaneous_review/ruff2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/ruff2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
