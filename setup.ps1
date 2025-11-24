# Setup script for Windows (PowerShell)
# Installs Python dependencies from requirements.txt

# Set error action preference to stop on errors only for missing files/commands
$ErrorActionPreference = "Continue"

Write-Host "Setting up project environment..." -ForegroundColor Green

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "Found Python: $pythonVersion" -ForegroundColor Cyan
} catch {
    Write-Host "ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    exit 1
}

# Check if requirements.txt exists
if (-not (Test-Path "requirements.txt")) {
    Write-Host "ERROR: requirements.txt not found in current directory" -ForegroundColor Red
    exit 1
}

# Upgrade pip to latest version
Write-Host "Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip 2>&1 | Where-Object { $_ -match "Successfully|already satisfied|Requirement" } | Write-Host

# Install dependencies from requirements.txt
Write-Host "Installing dependencies from requirements.txt..." -ForegroundColor Yellow
python -m pip install -r requirements.txt

Write-Host "Setup completed successfully!" -ForegroundColor Green
Write-Host "You can now run tests with: .\test.ps1" -ForegroundColor Cyan
