Param()
Write-Output "Installing requirements (pytest)..."
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

Write-Output "Setup complete."
