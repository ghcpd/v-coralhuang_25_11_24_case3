#!/bin/bash
# Setup script for Linux / macOS
# Installs Python dependencies from requirements.txt

set -e  # Exit on error

echo "Setting up project environment..."

# Check if Python is installed
if ! command -v python3 &> /dev/null && ! command -v python &> /dev/null; then
    echo "ERROR: Python is not installed or not in PATH"
    exit 1
fi

# Determine Python executable
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
else
    PYTHON_CMD="python"
fi

echo "Found Python: $($PYTHON_CMD --version)"

# Check if requirements.txt exists
if [ ! -f "requirements.txt" ]; then
    echo "ERROR: requirements.txt not found in current directory"
    exit 1
fi

# Upgrade pip to latest version
echo "Upgrading pip..."
$PYTHON_CMD -m pip install --upgrade pip > /dev/null

# Install dependencies from requirements.txt
echo "Installing dependencies from requirements.txt..."
$PYTHON_CMD -m pip install -r requirements.txt

echo "Setup completed successfully!"
echo "You can now run tests with: bash test.sh"
