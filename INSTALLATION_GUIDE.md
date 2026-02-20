# Installation Guide (Simple – for students)

Install Python and project dependencies so you can run the web app. Do this once per PC.

---

## What you need

1. **Python 3.8 or higher** (e.g. 3.11)  
   - Download from: https://www.python.org/downloads/  
   - During install, tick **“Add Python to PATH”**.

2. **This project folder**  
   - e.g. `C:\Users\ADMIN\Desktop\python project\restaurant_chatbot`

---

## Step 1: Open terminal in project folder

- Open the project folder in File Explorer.  
- In the address bar type `powershell` and press Enter (or right-click → Open in Terminal).

---

## Step 2: Create virtual environment (one time)

Type:

```powershell
python -m venv venv
```

This creates a `venv` folder. No need to do it again unless you delete `venv`.

---

## Step 3: Activate virtual environment

Type:

```powershell
.\venv\Scripts\Activate.ps1
```

You should see `(venv)` at the start of the line.

**If you get “execution policy” error:**  
Run this once:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then run the activate command again.

---

## Step 4: Install dependencies

Type:

```powershell
pip install -r requirements.txt
```

Wait until it finishes. You should see “Successfully installed …” for many packages.

---

## Step 5: Check it worked

Type:

```powershell
python -c "import flask; print('OK')"
```

If you see `OK`, installation is done.

---

## Summary

1. Install Python (with “Add to PATH”).  
2. Open terminal in project folder.  
3. `python -m venv venv`  
4. `.\venv\Scripts\Activate.ps1`  
5. `pip install -r requirements.txt`  

After this, use **HOW_TO_RUN.md** to run the app and open it in the browser.

---

## Common issues

- **“pip is not recognized”**  
  Use: `python -m pip install -r requirements.txt`

- **“Access denied” when installing**  
  Make sure `(venv)` is shown (venv is active). If not, run Step 3 again.

- **“No such file or directory: app.py”**  
  You must be inside the project folder (the one that contains `app.py`). Use `cd` to go there first.
