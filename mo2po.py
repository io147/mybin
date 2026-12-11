#!/data/data/com.termux/files/usr/bin/env python
"\nConvert the .mo translation catalogues back to .po. Runs msgunfmt on each .mo file (or uses a pure-Python fallback with --fallback), writes the .po next to it and deletes the original unless -k is given; -r walks the directories.\n\nUsage:\n    mo2po PATH [-k] [-r] [--fallback]\n\nPositional arguments:\n    path Path to .mo file or directory containing .mo files\n\nOptions:\n    -k, --keep Keep original .mo files (don't remove) -r, --recursive Process directories recursively -v, --verbose Show detailed progress messages --fallback Use pure Python fallback method (doesn't require gettext utilities)\n\nExamples:\n    $ mo2po locale/ -r -k\n\nCommand-line script:\n    run python mo2po.py or the mo2po command.\n\n"
# Compatibility launcher: source relocated to text_language_translation/mo2po.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/mo2po.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
