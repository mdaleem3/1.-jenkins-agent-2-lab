#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"
mkdir -p output
PYTHONPATH="$ROOT_DIR/src" python3 -m unittest discover -s tests -v 2>&1 | tee output/test-results.txt
