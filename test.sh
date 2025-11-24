#!/bin/bash
# Test runner script for Linux / macOS
# Runs pytest on the tests directory

set -e  # Exit on error

echo "Running tests..."

# Determine Python executable
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
else
    PYTHON_CMD="python"
fi

# Check if pytest is installed
if ! $PYTHON_CMD -m pytest --version > /dev/null 2>&1; then
    echo "ERROR: pytest is not installed"
    echo "Run: bash setup.sh"
    exit 1
fi

# Run tests with verbose output
$PYTHON_CMD -m pytest tests/ -v --tb=short

echo ""
echo "All tests passed!"
