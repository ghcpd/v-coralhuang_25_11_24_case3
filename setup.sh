#!/usr/bin/env bash
set -euo pipefail

python -m pip install --user --upgrade pip
python -m pip install --user -r requirements.txt

echo "Dependencies installed."
