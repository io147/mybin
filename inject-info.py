#!/data/data/com.termux/files/usr/bin/env python
'Inject personal metadata from ``~/.myinfo`` into Python project files.\n\nTwo engines are bundled:\n\n* ``structured`` — edits ``pyproject.toml``/``setup.cfg``/``setup.py`` in a\n  single project using format-aware parsers (``tomlkit``/``ast``).\n* ``scan`` — walks a directory tree and rewrites ``setup.py``, ``setup.cfg``,\n  ``pyproject.toml``, ``MANIFEST.in``, ``tox.ini`` and ``Pipfile`` with\n  regular-expression based transformations.\n'
# Compatibility launcher: source relocated to miscellaneous_review/inject-info.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/inject-info.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
