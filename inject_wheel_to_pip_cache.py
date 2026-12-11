#!/data/data/com.termux/files/usr/bin/env python
"\nPut a local wheel into pip's HTTP cache so pip can install it offline. Copies the wheel into the pip cache dir layout that matches a file:// URL, computes the sha224 cache key pip expects and writes the JSON metadata next to it, extracted from the wheel's METADATA file.\n\nUsage:\n    inject_wheel_to_pip_cache WHEEL.whl\n\nExamples:\n    $ inject_wheel_to_pip_cache dist/pkg-1.0-py3-none-any.whl Runs as a script (python inject_wheel_to_pip_cache.py) in the directory it should act on; the module can also be imported.\n\n"
# Compatibility launcher: source relocated to python_dev_packaging/inject_wheel_to_pip_cache.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/inject_wheel_to_pip_cache.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
