#!/usr/bin/env bash
# Run ty against root-level Python scripts using Python 3.11 typing semantics.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
if ! command -v ty >/dev/null 2>&1; then
    echo "error: ty is not installed or not on PATH" >&2
    exit 127
fi
shopt -s nullglob
files=( *.py )
if ((${#files[@]} == 0)); then
    echo "No root-level Python files found." >&2
    exit 0
fi
exec ty check --python-version 3.11 "${files[@]}"
