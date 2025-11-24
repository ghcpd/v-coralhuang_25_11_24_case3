#!/usr/bin/env bash
set -euo pipefail

# Cross-platform friendly setup for POSIX shells
echo "Installing requirements (pytest)..."
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo "Setup complete."
