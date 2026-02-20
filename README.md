# Spice Garden – Restaurant Reservation (Web App)

A web-based Indian restaurant chatbot with **login/signup**, **menu**, **reservations**, **chatbot**, and **loyalty points**. Built with Python (Flask), HTML/CSS/JS, and SQLite.

---

## Where Things Are

| What you need | File / place |
|---------------|--------------|
| **Project overview & workflow** | This file (README.md) |
| **How to run the app** | [HOW_TO_RUN.md](HOW_TO_RUN.md) |
| **How to install (setup)** | [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md) |
| **List of dependencies** | [requirements.txt](requirements.txt) and [DEPENDENCIES.md](DEPENDENCIES.md) |

---

## Project Workflow (How the app works)

1. **Entry point**  
   You run the app with `python app.py`.  
   - **File:** `app.py`  
   - It creates the Flask app, connects the database, and starts the server.

2. **Routes (pages & actions)**  
   All URLs (home, login, signup, menu, book table, chatbot, etc.) are defined in **`app.py`**.  
   - Each `@app.route(...)` maps a URL to a function that either shows a page or handles form submit.

3. **Database (users, reservations, menu)**  
   Tables and how data is stored are in **`models.py`**.  
   - User, Reservation, MenuItem.  
   - SQLite database file: `restaurant.db` (created when you first run the app).

4. **Forms (login, signup, reservation)**  
   Form fields and validation are in **`forms.py`**.  
   - LoginForm, SignupForm, ReservationForm.

5. **Chatbot logic**  
   When you type in the chatbot, the message is processed in **`chatbot_logic.py`**.  
   - Handles: menu, book table, cancel, loyalty, help, etc.  
   - Used by `app.py` on the `/chatbot` route.

6. **UI (what you see)**  
   - **HTML:** `templates/` (e.g. `index.html`, `login.html`, `menu.html`, `chatbot.html`).  
   - **CSS:** `static/css/style.css`.  
   - **JS:** `static/js/main.js`.  
   - Base layout (navbar, footer) is in `templates/base.html`.

So: **workflow = app.py (routes) → models.py (data) + forms.py (forms) + chatbot_logic.py (chat) + templates/ & static/ (UI).**

---

## Features

- **Login & Sign up** – Username, email (optional), password. Stored in database.
- **Menu** – Indian cuisine, categories, filters (vegetarian, vegan, gluten-free).
- **Book table** – Date, time, party size, indoor/outdoor. Saves in database, shows confirmation.
- **My reservations** – View and cancel your bookings.
- **Chatbot** – Ask about menu, reservations, loyalty, hours.
- **Loyalty points** – Earn 10 points per guest; rewards at 100, 200, 500 points.

---

## Tech Stack

- **Backend:** Python, Flask  
- **Database:** SQLite (via Flask-SQLAlchemy)  
- **Frontend:** HTML, CSS, JavaScript, Bootstrap 5  
- **Auth:** Flask-Login, bcrypt  

---

## Quick Start (after installation)

1. Open terminal in project folder.  
2. Activate venv: `.\venv\Scripts\Activate.ps1`  
3. Run: `python app.py`  
4. Open browser: **http://localhost:5000**  

For step-by-step install and run, see **INSTALLATION_GUIDE.md** and **HOW_TO_RUN.md**.

---

## License

This project is open source and for educational purposes.
