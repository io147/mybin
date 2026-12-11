#!/data/data/com.termux/files/usr/bin/env python
'\nSave full paths of files installed by selected Termux packages to ~/x11.txt. Packages that are not installed are skipped silently.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/listx11.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/listx11.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
