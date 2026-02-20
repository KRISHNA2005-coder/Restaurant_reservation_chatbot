# How to Run the Project (Web UI)

Follow these steps to run the app and use it in the browser.

---

## Step 1: Open terminal in project folder

- Go to: `C:\Users\ADMIN\Desktop\python project\restaurant_chatbot`
- Right-click → **Open in Terminal** (or open PowerShell/CMD and `cd` to this folder)

---

## Step 2: Activate virtual environment

Type:

```powershell
.\venv\Scripts\Activate.ps1
```

You should see `(venv)` at the start of the line.  
If you get an error, run this once:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then try the activate command again.

---

## Step 3: Start the app

Type:

```powershell
python app.py
```

Wait until you see something like:

```
✅ Database initialized!
 * Running on http://0.0.0.0:5000
```

---

## Step 4: Open in browser

Open Chrome/Edge/Firefox and go to:

**http://localhost:5000**

You can now:

- Sign up → Login → View Menu → Book a table → Use the Chatbot → Check loyalty points.

---

## Stop the app

In the terminal where the app is running, press **Ctrl + C**.

---

## If something goes wrong

- **“python is not recognized”**  
  Install Python and make sure you’re in the project folder and venv is activated.

- **“No module named …”**  
  Install dependencies:  
  `pip install -r requirements.txt`

- **“Port 5000 already in use”**  
  Close the other app using port 5000, or in `app.py` change the last line to use another port (e.g. `port=5001`).

- **Venv not activating**  
  Use: `.\venv\Scripts\Activate.ps1` in PowerShell, or `venv\Scripts\activate.bat` in CMD.

For full setup from scratch, see **INSTALLATION_GUIDE.md**.
