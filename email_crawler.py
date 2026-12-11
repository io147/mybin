#!/data/data/com.termux/files/usr/bin/env python
'\nCrawl a website two levels deep, cache the pages in SQLite and collect e-mail addresses. Starts at the URL given on the command line, follows same-host links, stores each page in data/crawler.sqlite and its HTML in data/html/, then writes the harvested addresses to data/emails.csv and the domains to data/domains.csv. Logs go to logs/.\n\nUsage:\n    email_crawler URL\n\nExamples:\n    $ email_crawler https://example.com Runs as a script (python email_crawler.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to web_network_download/email_crawler.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/email_crawler.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
