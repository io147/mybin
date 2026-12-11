#!/data/data/com.termux/files/usr/bin/env python
'\nCheck (and optionally fix) a package\'s __init__.py exports. Analysis / deduplication ------------------------ check_funcs.py is a strict subset of check_exports.py (same AST scanning, no autofix), so it maps to the check subcommand and the larger script maps to check --fix. The loguru dependency was dropped in favour of plain printing; the duplicated autofix/__all__ assembly logic was factored into one helper. A name counts as "defined" when it is a top-level public function, class or UPPER_CASE constant in a sibling module, and as "exported" when it (or its module) is imported in __init__.py or listed in __all__. Examples -------- python3 package_exports_tool.py check mypackage/ python3 package_exports_tool.py check mypackage/ --fix --dry-run python3 package_exports_tool.py check mypackage/ --fix\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/package_exports_tool.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/package_exports_tool.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
