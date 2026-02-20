# Fix Virtual Environment Script
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Fixing Virtual Environment" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if venv is active and deactivate
if ($env:VIRTUAL_ENV) {
    Write-Host "Deactivating current virtual environment..." -ForegroundColor Yellow
    deactivate
}

# Remove old venv
if (Test-Path "venv") {
    Write-Host "Removing old virtual environment..." -ForegroundColor Yellow
    Remove-Item -Recurse -Force venv
    Write-Host "[SUCCESS] Old venv removed!" -ForegroundColor Green
}

# Check Python version
Write-Host ""
Write-Host "Checking Python installation..." -ForegroundColor Yellow
$pythonVersion = python --version
Write-Host "Found: $pythonVersion" -ForegroundColor Green

# Create new venv
Write-Host ""
Write-Host "Creating new virtual environment..." -ForegroundColor Yellow
python -m venv venv
if ($LASTEXITCODE -ne 0) {
    Write-Host "[ERROR] Failed to create virtual environment!" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}
Write-Host "[SUCCESS] Virtual environment created!" -ForegroundColor Green

# Activate venv
Write-Host ""
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"
if ($LASTEXITCODE -ne 0) {
    Write-Host "[WARNING] Activation script failed, trying alternative..." -ForegroundColor Yellow
}

# Verify Python path
Write-Host ""
Write-Host "Verifying Python path..." -ForegroundColor Yellow
$pythonPath = (Get-Command python).Source
Write-Host "Python path: $pythonPath" -ForegroundColor Green

if ($pythonPath -notlike "*venv*") {
    Write-Host "[WARNING] Python path doesn't seem to be in venv!" -ForegroundColor Yellow
    Write-Host "Trying to use venv Python directly..." -ForegroundColor Yellow
    $venvPython = ".\venv\Scripts\python.exe"
    if (Test-Path $venvPython) {
        Write-Host "Using: $venvPython" -ForegroundColor Green
    }
}

# Upgrade pip
Write-Host ""
Write-Host "Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip --quiet
Write-Host "[SUCCESS] pip upgraded!" -ForegroundColor Green

# Install dependencies
Write-Host ""
Write-Host "Installing dependencies..." -ForegroundColor Yellow
python -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host "[ERROR] Some packages failed to install!" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "[SUCCESS] Virtual environment fixed!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next step: Run 'python app.py'" -ForegroundColor Cyan
Write-Host ""
Read-Host "Press Enter to exit"
