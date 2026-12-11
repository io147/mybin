#!/data/data/com.termux/files/usr/bin/env python
'\nGroup similar files by ssdeep hash with minified function names. Computes the ssdeep digests, keeps the pairs above the similarity threshold in simz.json and optionally moves each related cluster into a groupNNN subdirectory (-g). The internal helpers carry single-letter names from an earlier size-optimisation pass.\n\nUsage:\n    ssdiper2 [-g]\n\nOptions:\n    -g, --group-similar Move similar files into group001, group002, ... subdirs based on simz.json\n\nExamples:\n    $ ssdiper2 -g\n\nCommand-line script:\n    run python ssdiper2.py or the ssdiper2 command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/ssdiper2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/ssdiper2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
