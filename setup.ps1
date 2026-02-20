# Restaurant Chatbot - Dependency Installer (PowerShell)
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Restaurant Chatbot - Dependency Installer" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if venv exists
if (-not (Test-Path "venv")) {
    Write-Host "[INFO] Virtual environment not found!" -ForegroundColor Yellow
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[ERROR] Failed to create virtual environment!" -ForegroundColor Red
        Read-Host "Press Enter to exit"
        exit 1
    }
    Write-Host "[SUCCESS] Virtual environment created!" -ForegroundColor Green
    Write-Host ""
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"
if ($LASTEXITCODE -ne 0) {
    Write-Host "[WARNING] Activation script failed, trying alternative method..." -ForegroundColor Yellow
    # Try alternative activation
    & "venv\Scripts\python.exe" -m pip --version
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[ERROR] Failed to activate virtual environment!" -ForegroundColor Red
        Write-Host "Try running: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser" -ForegroundColor Yellow
        Read-Host "Press Enter to exit"
        exit 1
    }
}

Write-Host "[SUCCESS] Virtual environment activated!" -ForegroundColor Green
Write-Host ""

# Upgrade pip
Write-Host "Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip --quiet
Write-Host "[SUCCESS] pip upgraded!" -ForegroundColor Green
Write-Host ""

# Install dependencies
Write-Host "Installing dependencies from requirements.txt..." -ForegroundColor Yellow
Write-Host ""

python -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "[ERROR] Some packages failed to install!" -ForegroundColor Red
    Write-Host "Please check the error messages above." -ForegroundColor Red
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "[SUCCESS] All dependencies installed!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verify installation
Write-Host "Verifying installation..." -ForegroundColor Yellow
try {
    python -c "import flask; print('✅ Flask version:', flask.__version__)"
    python -c "import flask_login; print('✅ Flask-Login: OK')"
    python -c "import bcrypt; print('✅ bcrypt: OK')"
    python -c "import flask_sqlalchemy; print('✅ Flask-SQLAlchemy: OK')"
    python -c "import wtforms; print('✅ WTForms: OK')"
    python -c "import flask_wtf; print('✅ Flask-WTF: OK')"
} catch {
    Write-Host "[WARNING] Some verification checks failed, but packages may still be installed." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Installation Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Keep this terminal open (venv is activated)" -ForegroundColor White
Write-Host "2. Run: python app.py (when Flask app is ready)" -ForegroundColor White
Write-Host ""
Write-Host "To activate venv later:" -ForegroundColor Cyan
Write-Host "  .\venv\Scripts\Activate.ps1" -ForegroundColor White
Write-Host ""
Read-Host "Press Enter to exit"
