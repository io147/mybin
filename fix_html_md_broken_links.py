#!/data/data/com.termux/files/usr/bin/env python
'\nRepair relative links in Markdown and HTML files against a static directory. Walks the current directory, and for every href whose target does not exist locally but does exist under /sdcard/_static rewrites the link to the absolute path. The original file is kept as .bak.\n\nUsage:\n    fix_html_md_broken_links\n\nExamples:\n    $ fix_html_md_broken_links Runs as a script (python fix_html_md_broken_links.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/fix_html_md_broken_links.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/fix_html_md_broken_links.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
