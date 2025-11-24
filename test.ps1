# Test Script for Windows (PowerShell)
# This script runs all tests using pytest

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Running Tests" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is available
try {
    $null = python --version 2>&1
} catch {
    Write-Host "ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    exit 1
}

# Check if pytest is installed
Write-Host "Checking pytest installation..." -ForegroundColor Yellow
$pipList = python -m pip list 2>&1 | Select-String "pytest"
if (-not $pipList) {
    Write-Host "pytest is not installed. Running setup first..." -ForegroundColor Yellow
    Write-Host ""
    & .\setup.ps1
    Write-Host ""
}

# Run tests
Write-Host "Running pytest..." -ForegroundColor Yellow
Write-Host ""

python -m pytest tests/ -v --tb=short

$exitCode = $LASTEXITCODE

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan

if ($exitCode -eq 0) {
    Write-Host "All tests passed!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Green
} else {
    Write-Host "Some tests failed!" -ForegroundColor Red
    Write-Host "========================================" -ForegroundColor Red
    Write-Host ""
    Write-Host "To see more details, run:" -ForegroundColor Yellow
    Write-Host "  python -m pytest tests/ -v" -ForegroundColor White
}

exit $exitCode
