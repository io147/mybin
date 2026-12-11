#!/data/data/com.termux/files/usr/bin/env python
'\nFlatten the only-child subdirectory chains and remove the empty directories. Repeatedly moves the single subdirectory of a directory up to its parent, then deletes the empty directories bottom-up under the given root.\n\nUsage:\n    flatten_only_children [ROOT]\n\nPositional arguments:\n    root Root directory (default: .)\n\nExamples:\n    $ flatten_only_children ~/downloads\n\nCommand-line script:\n    run python flatten_only_children.py or the flatten_only_children command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/flatten_only_children.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/flatten_only_children.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
