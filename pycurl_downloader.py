#!/data/data/com.termux/files/usr/bin/env python
'\nDownload the URLs of a list into downloads/ with pycurl. Reads the URLs from a file, fetches them concurrently with pycurl (30 s timeout, browser user agent), derives the file name from the URL and writes the failures to a failed list for a retry.\n\nUsage:\n    pycurl_downloader URLS.txt\n\nExamples:\n    $ pycurl_downloader urls.txt Runs as a script (python pycurl_downloader.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to web_network_download/pycurl_downloader.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/pycurl_downloader.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
