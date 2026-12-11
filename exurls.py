#!/data/data/com.termux/files/usr/bin/env python
'\nExtract the links of a web page and save them to files. Fetches the URL with a browser-like session, parses the href/src attributes with BeautifulSoup, splits the internal and the external links and writes both lists to the current directory.\n\nUsage:\n    exurls URL\n\nPositional arguments:\n    url Target URL\n\nExamples:\n    $ exurls https://example.com\n\nCommand-line script:\n    run python exurls.py or the exurls command.\n\n'
# Compatibility launcher: source relocated to web_network_download/exurls.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/exurls.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
