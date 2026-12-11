#!/data/data/com.termux/files/usr/bin/env python
'\nReport the files added or removed in every commit of a repository. Walks the history through subprocess, GitPython, pygit2 or Dulwich (-b), prints each commit with the added and removed paths, can skip the commits without changes and limit the walk with --max-commits.\n\nUsage:\n    gitreportx [repo] [-b BACKEND] [--only-with-changes] [--max-commits N]\n\nPositional arguments:\n    repo Path to the Git repository (default: current directory)\n\nOptions:\n    -b, --backend --only-with-changes Skip commits that neither added nor removed any files --max-commits Stop after processing N commits\n\nExamples:\n    $ gitreportx . --only-with-changes --max-commits 50\n\nCommand-line script:\n    run python gitreportx.py or the gitreportx command.\n\n'
# Compatibility launcher: source relocated to git_github/gitreportx.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/gitreportx.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
