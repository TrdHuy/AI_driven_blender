#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
[ "$(uname -s)" = "Linux" ] && [ "$(uname -m)" = "x86_64" ] || { echo "Requires Linux x86_64" >&2; exit 2; }
python3 -c 'import sys; assert sys.version_info[:2] == (3,13), "Requires CPython 3.13"'
test -d "$HERE/wheelhouse" || { echo "Missing offline wheelhouse" >&2; exit 2; }
python3 -m venv "$HERE/.venv"
"$HERE/.venv/bin/python" -m pip install --no-index --only-binary=:all: --find-links "$HERE/wheelhouse" -r "$HERE/requirements.txt"
"$HERE/.venv/bin/python" -c 'import UnityPy, PIL, texture2ddecoder, etcpak'
echo "Ready: $HERE/.venv/bin/python $HERE/extract.py --help"
