#!/data/data/com.termux/files/usr/bin/env python
'\nTurn the module docstrings of a source tree into prompt files. Extracts the module docstring of every Python file with ast, reformats it into 80-column prose without its LiveDoc: line and writes one .txt per module into the prompt directory, optionally also a modules.json index; --remove strips the docstring from the source file instead.\n\nUsage:\n    xm [--root DIR] [--out-dir DIR] [-j] [-r]\n\nOptions:\n    -j, --json Additionally write a single aggregated modules.json. -r, --remove Remove the module docstring from each source .py file in place. --root Directory to scan recursively (default: cwd). --out-dir\n\nExamples:\n    $ xm --root src --out-dir prompts -j\n\nCommand-line script:\n    run python xm.py or the xm command.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/xm.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/xm.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
