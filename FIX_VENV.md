# Fix Virtual Environment Issue

## Problem
Your virtual environment is pointing to Python 3.12, but you have Python 3.11.9 installed.

## Solution: Recreate Virtual Environment

### Step 1: Deactivate Current Venv (if active)
```powershell
deactivate
```

### Step 2: Remove Old Virtual Environment
```powershell
Remove-Item -Recurse -Force venv
```

### Step 3: Create New Virtual Environment
```powershell
python -m venv venv
```

### Step 4: Activate New Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```

If you get execution policy error:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Step 5: Verify Python Path
```powershell
python --version
where python
```

Should show Python 3.11.9 and path inside venv folder.

### Step 6: Upgrade pip
```powershell
python -m pip install --upgrade pip
```

### Step 7: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 8: Run Application
```powershell
python app.py
```

## Quick Fix Script

Or run this all at once:
```powershell
deactivate
Remove-Item -Recurse -Force venv
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```
