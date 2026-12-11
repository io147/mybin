#!/data/data/com.termux/files/usr/bin/env python
"\nCommit, push and sync a repository in one command. The commit, push and sync subcommands stage the changes (optionally formatting them with black first), build the commit message, create or fork the GitHub repository when asked, configure the token remote from the environment and push the current branch.\n\nUsage:\n    gitsynctools {commit,push,sync} [options]\n\nSubcommands:\n    commit push sync\n\nOptions:\n    --commit --allow-dirty --repo --search-parent --init-if-missing --remote-name --branch --message --message-prefix --add-mode ... plus 22 more; run gitsynctools --help for the full list.\n\nExamples:\n    $ gitsynctools sync --message 'update' --set-upstream\n\nCommand-line script:\n    run python gitsynctools.py or the gitsynctools command.\n\n"
# Compatibility launcher: source relocated to git_github/gitsynctools.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/gitsynctools.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
