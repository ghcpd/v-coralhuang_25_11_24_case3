# Install Python dependencies in PowerShell (idempotent)
$ErrorActionPreference = "Stop"
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Write-Host "Dependencies installed."