#!/data/data/com.termux/files/usr/bin/env python
'\nCreate tar and tar.gz archives, with optional cleanup of the source folder. The tar subcommand writes a plain tarball, tgz a gzip one (creating the members in parallel) and both can delete the archived folder with --cleanup or keep it with --no-cleanup.\n\nUsage:\n    archive_merger {tar,tgz} FOLDER [--output PATH] [--cleanup]\n\nPositional arguments:\n    folder Folder to archive\n\nSubcommands:\n    tar Create TAR archive and optionally remove folder tgz Create TAR.GZ archive and cleanup contents\n\nOptions:\n    --output Output archive path --cleanup Remove folder after compression --no-cleanup Keep original files\n\nExamples:\n    $ archive_merger tgz project --cleanup\n\nCommand-line script:\n    run python archive_merger.py or the archive_merger command.\n\n'
# Compatibility launcher: source relocated to archive_compression/archive_merger.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/archive_merger.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
