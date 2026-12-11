#!/data/data/com.termux/files/usr/bin/env python
'\nCheck and fix the tag balance of HTML files. Walks the markup with the stdlib parser, reports the missing, unclosed and unexpected closing tags and with -a appends the missing ones and removes the stray ones in place.\n\nUsage:\n    html_tag_balancer [-a] [paths ...]\n\nOptions:\n    -a, --autofix Fix files in-place (append missing closing tags, remove unexpected ones)\n\nExamples:\n    $ html_tag_balancer -a pages/\n\nCommand-line script:\n    run python html_tag_balancer.py or the html_tag_balancer command.\n\n'
# Compatibility launcher: source relocated to git_github/html_tag_balancer.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/html_tag_balancer.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
