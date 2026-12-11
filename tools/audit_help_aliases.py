#!/usr/bin/env python3
"""Report Python call declarations containing a literal ``-h`` argument."""

from __future__ import annotations

import argparse
import ast
from pathlib import Path


def scan_file(path: Path) -> list[tuple[int, str, str]]:
    try:
        source = path.read_text(encoding="utf-8")
        tree = ast.parse(source, filename=str(path))
    except (OSError, UnicodeDecodeError, SyntaxError) as exc:
        print(f"skip {path}: {exc}")
        return []
    return [
        (node.lineno, ast.unparse(node.func), ast.get_source_segment(source, node) or "")
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and any(isinstance(arg, ast.Constant) and arg.value == "-h" for arg in node.args)
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path, help="files or dirs (default: repository root)")
    paths = parser.parse_args().paths or [Path(__file__).resolve().parent.parent]
    files: set[Path] = set()
    for path in paths:
        if path.is_file() and path.suffix == ".py":
            files.add(path)
        elif path.is_dir():
            files.update(path.rglob("*.py"))
    count = 0
    for path in sorted(files):
        for line, function, source in scan_file(path):
            count += 1
            print(f"{path}:{line}: {function}: {source}")
    if count:
        print(f"Found {count} literal -h call(s); review for built-in-help conflicts.")
    else:
        print("No literal -h call arguments found.")
    return int(bool(count))


if __name__ == "__main__":
    raise SystemExit(main())
