# Test runner script for Windows (PowerShell)
# Runs pytest on the tests directory

$ErrorActionPreference = "Stop"

Write-Host "Running tests..." -ForegroundColor Green

# Check if pytest is installed
try {
    python -m pytest --version > $null 2>&1
} catch {
    Write-Host "ERROR: pytest is not installed" -ForegroundColor Red
    Write-Host "Run: .\setup.ps1" -ForegroundColor Yellow
    exit 1
}

# Run tests with verbose output
python -m pytest tests/ -v --tb=short

if ($LASTEXITCODE -eq 0) {
    Write-Host "`nAll tests passed!" -ForegroundColor Green
} else {
    Write-Host "`nSome tests failed!" -ForegroundColor Red
    exit 1
}
