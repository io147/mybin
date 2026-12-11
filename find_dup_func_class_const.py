#!/data/data/com.termux/files/usr/bin/env python
'\nFind and consolidate the duplicate functions, classes and constants of a tree. Hashes the top-level definitions with ast, groups the identical ones and with -m writes them into dh.py, removing the copies from the sources and adding the imports they need.\n\nUsage:\n    find_dup_func_class_const [-m]\n\nOptions:\n    -m, --move Consolidate duplicate code blocks into dh.py and update files with required imports.\n\nExamples:\n    $ find_dup_func_class_const -m\n\nCommand-line script:\n    run python find_dup_func_class_const.py or the find_dup_func_class_const command.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/find_dup_func_class_const.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/find_dup_func_class_const.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
