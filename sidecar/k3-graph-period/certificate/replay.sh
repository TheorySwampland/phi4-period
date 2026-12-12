#!/bin/sh
# Recompute locally. The delivered records are read only.
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
dest=../.build/certificate
mkdir -p "$dest"
for item in modular quartic sector; do
    if [ "$#" -eq 0 ]; then
        uv run --no-project "$item.py" > "$dest/$item.json"
    else
        "$@" "$item.py" > "$dest/$item.json"
    fi
    cmp "$item.json" "$dest/$item.json"
    printf '%s.json agrees byte for byte\n' "$item"
done
