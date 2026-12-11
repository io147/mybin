#!/data/data/com.termux/files/usr/bin/env python
'\nScaffold a PyO3/maturin Rust extension project in the current directory. Writes Cargo.toml, src/lib.rs (a sum_as_string example bound with pyo3) and pyproject.toml configured for the maturin build backend, deriving the crate name from the argument or the directory name.\n\nUsage:\n    initmat [PACKAGE_NAME]\n\nExamples:\n    $ initmat fastsum Runs as a script (python initmat.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/initmat.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/initmat.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
