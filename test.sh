#!/bin/bash
# Test Script for Linux/macOS
# This script runs all tests using pytest

echo "========================================"
echo "Running Tests"
echo "========================================"
echo ""

# Determine Python command
if command -v python3 &> /dev/null; then
    PYTHON_CMD=python3
elif command -v python &> /dev/null; then
    PYTHON_CMD=python
else
    echo "ERROR: Python is not installed or not in PATH"
    exit 1
fi

# Check if pytest is installed
echo "Checking pytest installation..."
if ! $PYTHON_CMD -m pip list 2>&1 | grep -q pytest; then
    echo "pytest is not installed. Running setup first..."
    echo ""
    chmod +x setup.sh
    ./setup.sh
    echo ""
fi

# Run tests
echo "Running pytest..."
echo ""

$PYTHON_CMD -m pytest tests/ -v --tb=short

exitCode=$?

echo ""
echo "========================================"

if [ $exitCode -eq 0 ]; then
    echo "All tests passed!"
    echo "========================================"
else
    echo "Some tests failed!"
    echo "========================================"
    echo ""
    echo "To see more details, run:"
    echo "  $PYTHON_CMD -m pytest tests/ -v"
fi

exit $exitCode
