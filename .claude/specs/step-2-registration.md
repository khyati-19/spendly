# Step 2 — User Registration

## Goal

Implement the POST handler for `/register` so new users can create an account.

## What already exists

| File | Status |
|---|---|
| `templates/register.html` | Complete — form posts name, email, password to `/register` |
| `database/db.py` → `get_db()` | Complete — returns a SQLite connection with Row factory |
| `users` table | Complete — columns: id, name, email, password_hash, created_at |

## What you need to implement

In `app.py`, change the register route to handle both GET and POST:

```python
@app.route("/register", methods=["GET", "POST"])
def register():
    # GET: just show the form
    # POST: validate → check duplicate → hash password → insert → redirect
    ...
```

### Acceptance criteria

| # | Behaviour |
|---|---|
| 1 | GET `/register` still renders the form (no change) |
| 2 | All three fields (name, email, password) are required |
| 3 | Password must be at least 8 characters |
| 4 | If the email is already registered, re-render the form with the error: `"Email already registered."` |
| 5 | Password is stored as a hash — never plain text |
| 6 | On success, redirect to `/login` |
| 7 | On any validation error, re-render `register.html` passing `error=<message>` |

## Step-by-step implementation guide

### 1. Accept POST requests

Add `methods=["GET", "POST"]` to the route decorator and return early for GET:

```python
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("register.html")
    ...
```

### 2. Read form data

```python
name     = request.form.get("name", "").strip()
email    = request.form.get("email", "").strip().lower()
password = request.form.get("password", "")
```

### 3. Validate inputs

Check each field before touching the database:

```python
if not name or not email or not password:
    return render_template("register.html", error="All fields are required.")
if len(password) < 8:
    return render_template("register.html", error="Password must be at least 8 characters.")
```

### 4. Check for duplicate email

```python
db   = get_db()
user = db.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
if user:
    return render_template("register.html", error="Email already registered.")
```

### 5. Hash the password and insert the user

```python
from werkzeug.security import generate_password_hash   # add at top of file

hashed = generate_password_hash(password)
db.execute(
    "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
    (name, email, hashed),
)
db.commit()
```

### 6. Redirect to login

```python
return redirect(url_for("login"))
```

## Imports you will need

Make sure these are at the top of `app.py` (some may already be present):

```python
from flask import request, redirect, url_for, render_template
from werkzeug.security import generate_password_hash
from database.db import get_db
```

## Testing checklist

- [ ] Submit the form with all fields blank → error shown, no crash
- [ ] Submit with a 7-character password → "at least 8 characters" error
- [ ] Register with a fresh email → redirected to `/login`
- [ ] Register again with the same email → "Email already registered." error
- [ ] Check the database: `password_hash` should start with `scrypt:` or `pbkdf2:`, not the raw password
