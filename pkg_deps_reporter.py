#!/data/data/com.termux/files/usr/bin/env python
"\nReport the dependencies of the installed packages by reading their METADATA. Parses the Requires-Dist lines of a package's dist-info (-d sets the site-packages root) or of every installed package with -a, and prints or writes the dependency report (-w).\n\nUsage:\n    pkg_deps_reporter [package] [-a] [-w report.txt] [-d DIR]\n\nPositional arguments:\n    package Name of the specific target package to analyze.\n\nOptions:\n    -a, --all Process and report dependencies for all installed packages in the tree. -w, --write Save report to a file. Defaults to 'dependency_report.txt' if no filename given. -d, --directory Root path of the site-packages directory to parse (Defaults to current folder '.').\n\nExamples:\n    $ pkg_deps_reporter requests -w deps.txt\n\nCommand-line script:\n    run python pkg_deps_reporter.py or the pkg_deps_reporter command.\n\n"
# Compatibility launcher: source relocated to git_github/pkg_deps_reporter.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/pkg_deps_reporter.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
