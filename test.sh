#!/usr/bin/env bash
set -euo pipefail

echo "Running tests..."
python -m pytest -q

echo "Tests completed."
