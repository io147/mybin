#!/data/data/com.termux/files/usr/bin/env python
'\nCompare two Python files at the AST, bytecode or disassembly level. Modes select the comparison: ast dumps both syntax trees, dis shows the disassembly and the default diffs the compiled bytecode opcodes, so files that differ only in formatting or comments compare equal.\n\nUsage:\n    pdiff FILE1.py FILE2.py [--mode ast|dis|bytecode]\n\nPositional arguments:\n    files Files to compare\n\nExamples:\n    $ pdiff a.py b.py\n\nCommand-line script:\n    run python pdiff.py or the pdiff command.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/pdiff.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/pdiff.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
