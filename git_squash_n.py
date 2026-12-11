#!/data/data/com.termux/files/usr/bin/env python
'\nSquash the last N commits with a saved patch, reset and re-apply. Combines the patches of the last N commits into one file plus a metadata JSON, resets the branch by N commits, applies the patch again and commits the message of the newest commit; --dry-run shows the plan and --force stashes the uncommitted changes first.\n\nUsage:\n    git_squash_n N [--dry-run] [--force]\n\nPositional arguments:\n    N Number of commits to squash (e.g., 3)\n\nOptions:\n    -b, --backend Backend to use (some backends will fall back to subprocess for missing features) --patch-file Path to write combined patch --meta-file Path to write metadata JSON --force Stash uncommitted changes and proceed --dry-run Show actions without making changes\n\nExamples:\n    $ git_squash_n 3 --dry-run\n\nCommand-line script:\n    run python git_squash_n.py or the git_squash_n command.\n\n'
# Compatibility launcher: source relocated to git_github/git_squash_n.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/git_squash_n.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
