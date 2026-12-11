#!/data/data/com.termux/files/usr/bin/env python
'\nBuild a Rust/maturin extension and repackage it as a wheel. Runs cargo build --release, computes the platform wheel tag (cp3XX/free-threaded, normalised for 32-bit ARM) and packs the shared library with the expected .dist-info metadata into <name>-<version>-<tag>.whl.\n\nUsage:\n    maturer\n\nExamples:\n    $ maturer Run from the crate root; it needs Cargo.toml and a working cargo toolchain.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/maturer.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/maturer.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
