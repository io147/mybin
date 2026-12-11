#!/data/data/com.termux/files/usr/bin/env python
'\nArchive a directory into .tar or .tar.gz and optionally delete what was archived. The tar and tgz subcommands both take a folder and write an archive next to it (or to --output). --keep keeps the sources, while --cleanup-scope decides whether the folder itself or only its contents are removed afterwards.\n\nUsage:\n    archive_dir {tar,tgz} FOLDER [options]\n\nPositional arguments:\n    folder\n\nSubcommands:\n    tar tgz\n\nOptions:\n    --output --keep --quiet --cleanup-scope\n\nExamples:\n    $ archive_dir tgz photos --output photos.tar.gz\n\nCommand-line script:\n    run python archive_dir.py or the archive_dir command.\n\n'
# Compatibility launcher: source relocated to archive_compression/archive_dir.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/archive_dir.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
