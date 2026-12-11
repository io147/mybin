#!/data/data/com.termux/files/usr/bin/env python
'\nCheck HTML files for unbalanced tags with several parsers. --backend selects html.parser (default), lxml, html5lib, BeautifulSoup or tidy; each backend reports the mismatched closing tags, the unclosed elements and the stray end tags of the files below the current directory.\n\nUsage:\n    valhtml [-b html.parser|lxml|html5lib|bs4|tidy] [files ...]\n\nOptions:\n    -b, --backend\n\nExamples:\n    $ valhtml -b html5lib page.html\n\nCommand-line script:\n    run python valhtml.py or the valhtml command.\n\n'
# Compatibility launcher: source relocated to git_github/valhtml.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/valhtml.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
