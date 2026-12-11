#!/data/data/com.termux/files/usr/bin/env python
'\nRebuild a directory tree from a text listing or a screenshot. Same as :doc:`mk_tree` (identical implementation): the tree markup or the OCR result is turned into directories and files under --base, with --assume-dir, --keep-suffix and --dry-run.\n\nUsage:\n    mktree INPUT [--base DIR] [-d] [-n]\n\nPositional arguments:\n    input Text listing or screenshot image\n\nOptions:\n    --base Directory to build the tree in (default: current directory) -d, --assume-dir Entries without visible children are created as directories (default: files) -n, --dry-run Print the plan without creating anything --engine OCR engine (default: auto) --keep-suffix Keep tree -F suffixes (* @ = |) in names\n\nExamples:\n    $ mktree tree.txt --base ./rebuilt\n\nCommand-line script:\n    run python mktree.py or the mktree command.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/mktree.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/mktree.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
