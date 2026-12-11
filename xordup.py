#!/data/data/com.termux/files/usr/bin/env python
'\nFind the duplicate files of the current directory with an xor hash. Hashes every non-empty file in parallel with xorhash, groups the identical hashes and prints each group; -r keeps the first file of a group and deletes the rest.\n\nUsage:\n    xordup [-r]\n\nExamples:\n    $ xordup $ xordup -r Runs as a script (python xordup.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/xordup.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/xordup.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
