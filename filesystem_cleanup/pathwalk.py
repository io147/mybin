"""Compatibility wrapper for :meth:`pathlib.Path.walk` (Python 3.12+)."""

from __future__ import annotations

import os
from collections.abc import Callable, Iterator
from pathlib import Path


def walk(
    root: Path,
    *,
    top_down: bool = True,
    on_error: Callable[[OSError], None] | None = None,
    follow_symlinks: bool = False,
) -> Iterator[tuple[Path, list[str], list[str]]]:
    """Walk a tree with ``Path.walk`` semantics on Python 3.11 and older."""
    native_walk = getattr(root, "walk", None)
    if callable(native_walk):
        yield from native_walk(
            top_down=top_down,
            on_error=on_error,
            follow_symlinks=follow_symlinks,
        )
        return

    for current, directories, filenames in os.walk(
        root,
        topdown=top_down,
        onerror=on_error,
        followlinks=follow_symlinks,
    ):
        if not follow_symlinks:
            symlink_directories = [
                name for name in directories if (Path(current) / name).is_symlink()
            ]
            directories[:] = [name for name in directories if name not in symlink_directories]
            filenames.extend(symlink_directories)
        yield Path(current), directories, filenames
