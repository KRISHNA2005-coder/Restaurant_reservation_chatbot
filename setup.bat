@echo off
echo ========================================
echo Restaurant Chatbot - Dependency Installer
echo ========================================
echo.

REM Check if venv exists
if not exist "venv" (
    echo [ERROR] Virtual environment not found!
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] Failed to create virtual environment!
        pause
        exit /b 1
    )
    echo [SUCCESS] Virtual environment created!
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERROR] Failed to activate virtual environment!
    echo Try running: .\venv\Scripts\Activate.ps1 in PowerShell
    pause
    exit /b 1
)

echo [SUCCESS] Virtual environment activated!
echo.

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip
if errorlevel 1 (
    echo [WARNING] Failed to upgrade pip, continuing anyway...
)

echo.
echo Installing dependencies from requirements.txt...
echo.

REM Install dependencies
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo [ERROR] Some packages failed to install!
    echo Please check the error messages above.
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo [SUCCESS] All dependencies installed!
echo ========================================
echo.
echo Verifying installation...
python -c "import flask; print('Flask version:', flask.__version__)"
python -c "import flask_login; print('Flask-Login: OK')"
python -c "import bcrypt; print('bcrypt: OK')"
python -c "import flask_sqlalchemy; print('Flask-SQLAlchemy: OK')"
python -c "import wtforms; print('WTForms: OK')"

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Keep this terminal open (venv is activated)
echo 2. Run: python app.py (when Flask app is ready)
echo.
echo To activate venv later:
echo   venv\Scripts\activate.bat
echo.
pause
