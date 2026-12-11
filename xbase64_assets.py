#!/data/data/com.termux/files/usr/bin/env python
'\nExtract the base64-encoded assets of HTML/CSS/JS sources into the assets folder. Detects the data: URIs with tree-sitter or regexes, guesses the MIME type from the decoded signature, writes the assets into per-kind subdirectories with content-hashed names and can replace the URIs with the new paths, processing the tree concurrently with a JSON report.\n\nUsage:\n    xbase64_assets [paths ...]\n\nExamples:\n    $ xbase64_assets dist/ Runs as a script (python xbase64_assets.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/xbase64_assets.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/xbase64_assets.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
