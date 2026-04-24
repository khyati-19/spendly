# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run the development server (port 5001)
python app.py

# Run tests
pytest

# Run a single test file
pytest tests/test_foo.py

# Run a single test by name
pytest -k "test_name"
```

## Architecture

**Spendly** is a Flask-based personal expense tracker with SQLite storage.

### Key files

- `app.py` — All Flask routes and app initialization. Routes are grouped by section comments (auth, expenses, profile).
- `database/db.py` — SQLite connection helpers (`get_db`, `init_db`, `seed_db`). Currently a stub — students implement this in Step 1.
- `templates/base.html` — Base Jinja2 template with sticky navbar and footer; all other templates extend it.
- `static/css/style.css` — CSS custom properties define the design system (primary green `#1a472a`, accent orange `#c17f24`, danger red `#c0392b`).

### Implementation status

The project is structured as a guided tutorial. Many routes and backend features are stubs with comments like `# Students will write this file in Step X`:

| Feature | Status |
|---|---|
| Landing, Login/Register UI, Terms pages | Complete |
| Database layer (`database/db.py`) | Stub |
| User auth (register/login/logout) | Routes exist, logic not implemented |
| Expense CRUD (`/expenses/add`, `/edit`, `/delete`) | Routes exist, logic not implemented |
| Profile page | Not started |

### Data model (inferred from templates)

- **Users:** email, password, name
- **Expenses:** amount, category, date, description
- **Categories:** Bills, Food, Health, Transport

The app targets Indian users — currency is ₹ and sample data uses Indian names.
