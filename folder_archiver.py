#!/data/data/com.termux/files/usr/bin/env python
'\nArchive folders with the shutil formats and optionally remove them. The create subcommand packs each given folder as tar, tar.gz, tar.bz2, tar.xz or zip (-f), names the archive after the folder, deletes the source with --cleanup and previews with --dry-run.\n\nUsage:\n    folder_archiver create [folders ...] [-f FORMAT] [-o ARCHIVE] [--cleanup]\n\nPositional arguments:\n    folders ... Folder(s) to archive\n\nSubcommands:\n    create Archive a folder\n\nOptions:\n    -f, --format Archive format (default: tar) -o, --output Output archive path (single folder only) --cleanup Delete each folder after archiving (default: keep) -n, --dry-run Only show what would happen\n\nExamples:\n    $ folder_archiver create project --format gztar --cleanup\n\nCommand-line script:\n    run python folder_archiver.py or the folder_archiver command.\n\n'
# Compatibility launcher: source relocated to archive_compression/folder_archiver.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/folder_archiver.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
