#!/data/data/com.termux/files/usr/bin/env python
'\nReport how the local scripts use a Python package. Counts the imports and the attribute calls of the package (dh by default) across a directory of scripts, writes ~/dh_usage.txt and the charts subcommand adds the matplotlib bar charts of the most used names.\n\nUsage:\n    module_usage {report,charts} [--dir DIR] [--package dh] [--top-n N]\n\nSubcommands:\n    report Text report only (original module_usage.py). charts Text report + matplotlib charts (original module_usage_with_charts.py).\n\nOptions:\n    --dir --output --package --chart-dir --top-n --style\n\nExamples:\n    $ module_usage charts --package dh --top-n 15\n\nCommand-line script:\n    run python module_usage.py or the module_usage command.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/module_usage.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/module_usage.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
