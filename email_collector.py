#!/data/data/com.termux/files/usr/bin/env python
'\nCrawl a website, store the HTML in SQLite and harvest the e-mail addresses. Follows links on the same hostname (two levels deep) for the given start URL, keeps the pages in data/crawler.sqlite with the HTML under data/html/, extracts the e-mail addresses it finds and writes them to data/emails.csv (domains to data/domains.csv). --emails/-e only exports what is already in the database.\n\nUsage:\n    email_collector URL | --emails\n\nExamples:\n    $ email_collector https://example.com $ email_collector --emails Runs as a script (python email_collector.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to web_network_download/email_collector.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/email_collector.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
