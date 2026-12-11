#!/data/data/com.termux/files/usr/bin/env python
"\nRemove files listed in a text file (one path per line), reporting space freed.\n\nUsage:\n    python remove_files.py # uses list.txt python remove_files.py paths.txt # uses paths.txt python remove_files.py -n # dry run: show what would happen python remove_files.py -y -w 8 -v # no prompt, 8 workers, per-file output Lines that are blank or start with '#' are ignored. Duplicate paths are removed once. Missing files are skipped. Directories and other non-regular entries are reported as errors.\n\n"
# Compatibility launcher: source relocated to filesystem_cleanup/rmfiles.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/rmfiles.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
