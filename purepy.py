#!/data/data/com.termux/files/usr/bin/env python
'\nClassify PyPI packages as pure Python or as shipping native extensions. Reads the package names from a file, queries the PyPI JSON API for the available wheel tags (in a worker pool) and writes pure_python.txt, native_extensions.txt and not_found.txt with the classification.\n\nUsage:\n    purepy PACKAGES.txt [--pool-method map|starmap|imap_unordered|apply_async]\n\nPositional arguments:\n    package_list Path to a file with one package per line.\n\nOptions:\n    --pool-method Multiprocessing pool method to use for PyPI queries.\n\nExamples:\n    $ purepy packages.txt\n\nCommand-line script:\n    run python purepy.py or the purepy command.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/purepy.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/purepy.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
