#!/bin/bash
# Setup Script for Linux/macOS
# This script installs Python dependencies from requirements.txt

echo "========================================"
echo "Setting up Authentication API Project"
echo "========================================"
echo ""

# Check if Python is available
echo "Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_CMD=python3
    echo "Found: $(python3 --version)"
elif command -v python &> /dev/null; then
    PYTHON_CMD=python
    echo "Found: $(python --version)"
else
    echo "ERROR: Python is not installed or not in PATH"
    echo "Please install Python 3.7 or higher"
    exit 1
fi

echo ""

# Check if pip is available
echo "Checking pip installation..."
if $PYTHON_CMD -m pip --version &> /dev/null; then
    echo "Found: $($PYTHON_CMD -m pip --version)"
else
    echo "ERROR: pip is not available"
    exit 1
fi

echo ""

# Install dependencies
echo "Installing dependencies from requirements.txt..."
$PYTHON_CMD -m pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo ""
    echo "========================================"
    echo "Setup completed successfully!"
    echo "========================================"
    echo ""
    echo "Next steps:"
    echo "  1. Run tests: ./test.sh"
    echo "  2. Try correct example: $PYTHON_CMD src/correct_example.py"
    echo "  3. See outdated error: $PYTHON_CMD src/reproduce_outdated_error.py"
else
    echo ""
    echo "========================================"
    echo "Setup failed!"
    echo "========================================"
    echo "Please check the error messages above."
    exit 1
fi
