#!/data/data/com.termux/files/usr/bin/env python
'\nCheck the links of Markdown and HTML files and inline local images. Collects the href/src references and Markdown links, resolves the local ones against the file system, verifies the remote ones with a short HTTP request (8 s timeout) and can rewrite local images as data URIs. Files are scanned in parallel from the given root.\n\nUsage:\n    pylychee [ROOT] [--timeout SECONDS]\n\nPositional arguments:\n    root Folder to scan\n\nOptions:\n    --timeout\n\nExamples:\n    $ pylychee docs/\n\nCommand-line script:\n    run python pylychee.py or the pylychee command.\n\n'
# Compatibility launcher: source relocated to web_network_download/pylychee.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/pylychee.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
