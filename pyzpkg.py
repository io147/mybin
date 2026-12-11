#!/data/data/com.termux/files/usr/bin/env python
'Zip an installed package and install a loader stub for it. Locates the package in the user site-packages, copies its files into a .zip (compiling them first when possible), removes the original directory and writes a loader stub so the import still resolves through the archive.\n\nUsage:\n    pyzpkg PACKAGE [PACKAGE ...]\n\nExamples:\n    $ pyzpkg requests Modifies the installed package in place; keep a backup of site-packages.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/pyzpkg.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/pyzpkg.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
