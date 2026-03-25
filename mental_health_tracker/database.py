import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH  = os.path.join(BASE_DIR, 'mood_tracker.db')


def get_conn():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_conn()
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT    UNIQUE NOT NULL,
            email    TEXT    UNIQUE NOT NULL,
            password TEXT    NOT NULL
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS moods (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            text    TEXT,
            mood    TEXT,
            date    TEXT
        )
    """)
    conn.commit()
    conn.close()


def save_mood(user_id: int, text: str, mood: str, date: str):
    conn = get_conn()
    conn.execute(
        "INSERT INTO moods (user_id, text, mood, date) VALUES (?, ?, ?, ?)",
        (user_id, text, mood, date)
    )
    conn.commit()
    conn.close()


def get_last_10(user_id: int):
    """Return list of (date, mood) tuples — oldest first."""
    conn = get_conn()
    rows = conn.execute(
        "SELECT date, mood FROM moods WHERE user_id=? ORDER BY id DESC LIMIT 10",
        (user_id,)
    ).fetchall()
    conn.close()
    return list(reversed(rows))   # oldest → newest
