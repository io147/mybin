"""Small Linux-path helpers for pathlib-first scripts."""

from __future__ import annotations

from pathlib import Path


def relative_path(path: str | Path, start: str | Path | None = None) -> Path:
    """Return a relative path, including ``..`` when paths do not share a parent."""
    target = normalized_path(path)
    base = normalized_path(start if start is not None else Path.cwd())
    if not target.is_absolute():
        target = normalized_path(Path.cwd() / target)
    if not base.is_absolute():
        base = normalized_path(Path.cwd() / base)
    target_parts = target.parts
    base_parts = base.parts
    common = 0
    for target_part, base_part in zip(target_parts, base_parts):
        if target_part != base_part:
            break
        common += 1
    parts = ("..",) * (len(base_parts) - common) + target_parts[common:]
    return Path(*parts) if parts else Path(".")


def absolute_path(path: str | Path) -> Path:
    """Return an absolute, lexically normalized path without resolving symlinks."""
    candidate = Path(path)
    if not candidate.is_absolute():
        candidate = Path.cwd() / candidate
    return normalized_path(candidate)


def normalized_path(path: str | Path) -> Path:
    """Lexically normalize a path without resolving symlinks or touching the filesystem."""
    source = Path(path)
    absolute = source.is_absolute()
    stack: list[str] = []
    for part in source.parts:
        if part in {"", ".", source.anchor}:
            continue
        if part == "..":
            if stack and stack[-1] != "..":
                stack.pop()
            elif not absolute:
                stack.append(part)
            continue
        stack.append(part)
    if absolute:
        return Path(source.anchor, *stack)
    return Path(*stack) if stack else Path(".")
