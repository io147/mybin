#!/data/data/com.termux/files/usr/bin/env python
'\nMerge English→Persian translation files into one dictionary. Reads the JSON translation files it finds, merges the mappings (first value wins) and writes the combined dictionary back to disk.\n\nUsage:\n    merge_enfa\n\nExamples:\n    $ merge_enfa Runs as a script (python merge_enfa.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/merge_enfa.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/merge_enfa.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
