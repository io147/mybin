#!/data/data/com.termux/files/usr/bin/env python
'\nCollect the URLs found in the files and archives of a tree. Scans the text files and the members of the zip/tar/zst/br archives (nested archives included, size limit via -m), extracts every http(s) link, separates the GitHub ones and saves urls.txt plus gitlinks.txt/repos.txt.\n\nUsage:\n    furls [-o urls.txt] [-m MAX_MB] [-e .py,.md] [--max-recursion N]\n\nOptions:\n    -o, --output Output file (one URL per line). -m, --max-mb -e, --extensions Comma-separated list of file extensions to scan (e.g. .py,.md). If empty, all files are scanned. Applies to archive members too. --max-recursion Max nested-archive recursion depth (default 999).\n\nExamples:\n    $ furls -o urls.txt --max-mb 5\n\nCommand-line script:\n    run python furls.py or the furls command.\n\n'
# Compatibility launcher: source relocated to web_network_download/furls.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/furls.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
