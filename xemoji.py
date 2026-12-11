#!/data/data/com.termux/files/usr/bin/env python
'\nCollect the emoji used by the files of the current directory into emojis.json. Scans the files (20 MB limit, UTF-8 only) with a regex that covers the pictographic blocks, the variation selectors, the skin tones, the ZWJ sequences and the regional indicators and writes the sorted U+XXXX keys with their glyph to emojis.json.\n\nUsage:\n    xemoji\n\nExamples:\n    $ xemoji Runs as a script (python xemoji.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/xemoji.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/xemoji.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
