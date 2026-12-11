#!/data/data/com.termux/files/usr/bin/env python
'\nBenchmark the comment/docstring stripper of rmc3 on a tree of Python files. Copies the discovered sources into a temporary directory, runs the rmc3 transform pipeline over the copies with MAX_WORKERS processes and prints files/s, MiB/s and the error count, so the throughput of the cleaner can be measured without touching the originals.\n\nUsage:\n    benchrmc [PATH]\n\nPositional arguments:\n    path\n\nExamples:\n    $ benchrmc ~/code/bin\n\nCommand-line script:\n    run python benchrmc.py or the benchrmc command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/benchrmc.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/benchrmc.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
