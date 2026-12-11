#!/data/data/com.termux/files/usr/bin/env python
'\nCrawl a website and download its images. Breadth-first crawls the pages of the same host (--all-hosts opens it up), bounded by --max-pages and --max-depth, and saves every image into downloads (-o) under a sanitised name with dedup by content hash.\n\nUsage:\n    fetchimages URL [-o DIR] [--max-pages N] [--max-depth N]\n\nPositional arguments:\n    url Starting URL, e.g. https://example.com/\n\nOptions:\n    -o, --output Output directory (default: ./downloads) --max-pages Maximum number of HTML pages to crawl --max-depth Maximum link-following depth --all-hosts Follow links to external hosts too --timeout Per-request timeout in seconds\n\nExamples:\n    $ fetchimages https://example.com --max-pages 50\n\nCommand-line script:\n    run python fetchimages.py or the fetchimages command.\n\n'
# Compatibility launcher: source relocated to web_network_download/fetchimages.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/fetchimages.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
