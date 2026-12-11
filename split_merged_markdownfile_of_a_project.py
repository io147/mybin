#!/data/data/com.termux/files/usr/bin/env python
'Split a merged project document into a folder tree and files.\n\nSupported input:\n  * "## path/to/file.ext" (or "## `path/to/file.ext`") headings, each followed\n    by a fenced code block containing the file content.\n  * An optional fenced tree block (├── └── │ connectors). Its folders and\n    empty files are created even when they have no content section.\n  * Headings that are not file paths (e.g. "## Layout") are ignored.\n\nUsage:\n  python split_project.py merged.md -o taplo\n  python split_project.py merged.md -o taplo --dry-run\n  python split_project.py merged.md -o taplo --skip-placeholders\n'
# Compatibility launcher: source relocated to documents_pdf/split_merged_markdownfile_of_a_project.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/split_merged_markdownfile_of_a_project.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
