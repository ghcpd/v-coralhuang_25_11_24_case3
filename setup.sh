#!/usr/bin/env bash
# Install Python dependencies from requirements.txt (idempotent)
set -e
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo "Dependencies installed."