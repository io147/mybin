#!/usr/bin/env python3
"""Move root Python scripts into functional folders with root launchers.

Root launchers preserve old import names, ``python foo.py`` invocation,
``__file__``-relative behavior, executable bits, module docstrings, and shebangs.
The categorized sources live under the folders in
python_folderization_plan.json. Run from the repository root.
"""

from __future__ import annotations

import argparse
import ast
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKER = "# Compatibility launcher: source relocated to "


def make_launcher(source: Path, destination: Path, docstring: str | None) -> str:
    try:
        first = source.read_text(encoding="utf-8").splitlines()[0]
    except (OSError, IndexError):
        first = ""
    shebang = first + "\n" if first.startswith("#!") else ""
    doc = f"{docstring!r}\n" if docstring else ""
    relative = destination.relative_to(ROOT).as_posix()
    return (
        shebang
        + doc
        + f"{MARKER}{relative}.\n"
        + "from pathlib import Path as _Path\n"
        + f"_source_file = _Path(__file__).parent / {relative!r}\n"
        + "exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="perform moves and write root launchers")
    args = parser.parse_args()
    manifest_path = ROOT / "python_folderization_plan.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    entries: list[tuple[Path, Path, str, int]] = []
    errors: list[str] = []

    for item in manifest.get("classifications", []):
        name = item["file"]
        source = ROOT / name
        destination = ROOT / item.get("source_path", f"{item['proposed_folder']}/{name}")
        if not destination.is_file():
            if source.is_file() and MARKER not in source.read_text(encoding="utf-8")[:500]:
                try:
                    module = ast.parse(source.read_text(encoding="utf-8"), filename=str(source))
                    docstring = ast.get_docstring(module, clean=False)
                except (OSError, SyntaxError, UnicodeDecodeError) as exc:
                    errors.append(f"cannot prepare {name}: {exc}")
                    continue
                mode = source.stat().st_mode
            else:
                errors.append(f"missing moved source: {destination.relative_to(ROOT)}")
                continue
        else:
            try:
                module = ast.parse(destination.read_text(encoding="utf-8"), filename=str(destination))
                docstring = ast.get_docstring(module, clean=False)
                mode = destination.stat().st_mode
            except (OSError, SyntaxError, UnicodeDecodeError) as exc:
                errors.append(f"cannot prepare launcher for {name}: {exc}")
                continue
        wrapper = make_launcher(destination, destination, docstring)
        entries.append((source, destination, wrapper, mode))

    if errors:
        print("Refusing partial folderization:")
        for error in errors[:50]:
            print(f"  - {error}")
        return 1
    counts: dict[str, int] = {}
    for _source, destination, _wrapper, _mode in entries:
        counts[destination.parent.name] = counts.get(destination.parent.name, 0) + 1
    print(f"Prepared {len(entries)} source/launcher pair(s):")
    for folder, count in sorted(counts.items()):
        print(f"  {folder}/: {count}")
    if not args.apply:
        print("Dry run only. Use --apply to perform moves or repair launchers.")
        return 0

    moved: list[tuple[Path, Path]] = []
    created_launchers: list[Path] = []
    try:
        for source, destination, _wrapper, _mode in entries:
            if not destination.exists():
                destination.parent.mkdir(parents=True, exist_ok=True)
                os.replace(source, destination)
                moved.append((source, destination))
        for source, destination, wrapper, mode in entries:
            source.write_text(wrapper, encoding="utf-8")
            source.chmod(mode)
            created_launchers.append(source)
    except Exception:
        for source in created_launchers:
            source.unlink(missing_ok=True)
        for source, destination in reversed(moved):
            if destination.exists():
                os.replace(destination, source)
        raise

    manifest["status"] = "moved_with_root_compatibility_launchers"
    manifest["root_wrappers"] = len(created_launchers)
    manifest["source_files_moved"] = sum(1 for _source, destination, _wrapper, _mode in entries if destination.exists())
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote/repaired {len(created_launchers)} root compatibility launcher(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
