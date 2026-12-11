#!/data/data/com.termux/files/usr/bin/env python
'\nRun a program repeatedly until it fails. Executes the command in a loop (optionally -p in parallel), stops at the first exit status outside the accepted codes, sleeps between the iterations and reports the failing output.\n\nUsage:\n    failtest [--code 0] [-s SECONDS] [-p N] COMMAND ...\n\nPositional arguments:\n    command Command to run\n\nOptions:\n    --code Allowed exit codes [DEFAULT: 0] -s, --sleep Sleep between iterations [DEFAULT: %(default)s] -p, --parallel Number of parallel processes [DEFAULT: %(default)s]\n\nExamples:\n    $ failtest -s 0.1 -p 4 pytest -x tests\n\nCommand-line script:\n    run python failtest.py or the failtest command.\n\n'
# Compatibility launcher: source relocated to git_github/failtest.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/failtest.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
