#!/data/data/com.termux/files/usr/bin/env python
'\nApply line-by-line translations from a sidecar JSON file to a Python file in place.\n\nUsage:\n    python apply_translations.py path/to/file.py Expects a JSON file beside the .py file (same stem, .json extension), of the form: { "translations": { "original line (with indentation)": "translated line", ... } } Leading indentation of the original line is preserved even if the translation value has had its leading whitespace stripped (as in your example).\n\n'
# Compatibility launcher: source relocated to text_language_translation/imfertrans.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/imfertrans.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
