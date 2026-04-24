import sqlite3
import os
from flask import g, current_app
from werkzeug.security import generate_password_hash


def get_db():
    if 'db' not in g:
        db_path = current_app.config.get(
            'DATABASE',
            os.path.join(os.path.dirname(__file__), 'spendly.db')
        )
        g.db = sqlite3.connect(db_path)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def init_db():
    db = get_db()
    db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            name          TEXT    NOT NULL,
            email         TEXT    UNIQUE NOT NULL,
            password_hash TEXT    NOT NULL,
            created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    db.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id     INTEGER NOT NULL,
            amount      REAL    NOT NULL,
            category    TEXT    NOT NULL,
            date        TEXT    NOT NULL,
            description TEXT,
            created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)
    db.commit()


def seed_db():
    db = get_db()

    count = db.execute("SELECT COUNT(*) FROM expenses").fetchone()[0]
    if count > 0:
        return

    users = [
        ("Priya Sharma", "priya@example.com", generate_password_hash("password123")),
        ("Arjun Mehta",  "arjun@example.com", generate_password_hash("password123")),
    ]
    db.executemany(
        "INSERT OR IGNORE INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        users
    )

    expenses = [
        ("priya@example.com", 1200.00, "Bills",     "2026-04-01", "Electricity bill"),
        ("priya@example.com",  350.00, "Food",      "2026-04-03", "Groceries from DMart"),
        ("priya@example.com",  800.00, "Transport", "2026-04-05", "Monthly metro pass"),
        ("priya@example.com",  500.00, "Health",    "2026-04-10", "Pharmacy — vitamins"),
        ("arjun@example.com", 2200.00, "Bills",     "2026-04-02", "Internet + OTT subscriptions"),
        ("arjun@example.com",  450.00, "Food",      "2026-04-04", "Zomato order"),
        ("arjun@example.com",  150.00, "Transport", "2026-04-06", "Auto rickshaw fare"),
        ("arjun@example.com",  999.00, "Health",    "2026-04-12", "Doctor consultation"),
    ]

    for email, amount, category, date, description in expenses:
        user = db.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
        if user:
            db.execute(
                """INSERT INTO expenses (user_id, amount, category, date, description)
                   VALUES (?, ?, ?, ?, ?)""",
                (user['id'], amount, category, date, description)
            )

    db.commit()
