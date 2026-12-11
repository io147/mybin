#!/data/data/com.termux/files/usr/bin/env python
'\nDetect and refactor the duplicate Python objects of a tree. Hashes the top-level definitions, writes the exact duplicate JSON report, with -r moves the ones appearing more than five times into utils.py and updates the imports, and -f adds a fuzzy report (ssdeep + rapidfuzz) of the objects above 50 % similarity.\n\nUsage:\n    dup_detector [-r] [-f]\n\nOptions:\n    -r, --refactor Move duplicates with >5 appearances to utils.py and update imports. -f, --fuzzy Generate a report for objects with >50% similarity using ssdeep and rapidfuzz.\n\nExamples:\n    $ dup_detector -f\n\nCommand-line script:\n    run python dup_detector.py or the dup_detector command.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/dup_detector.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/dup_detector.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
