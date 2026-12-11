#!/data/data/com.termux/files/usr/bin/env python
'\nMerge several dictionaries into one JSON file, detecting the translation direction. Discovers the dictionary inputs, decides for each pair which side is English (a plain ASCII heuristic), normalises the values and writes a single merged mapping with unique file names when the target already exists.\n\nUsage:\n    mergedic [inputs ...]\n\nExamples:\n    $ mergedic dic/*.json Runs as a script (python mergedic.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/mergedic.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/mergedic.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
