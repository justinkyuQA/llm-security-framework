import sqlite3
import json
from datetime import datetime

DB_PATH = "llmsec.db"

def _conn():
    return sqlite3.connect(DB_PATH)

def init_db():
    with _conn() as c:
        c.execute("""
        CREATE TABLE IF NOT EXISTS runs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            payload TEXT
        )
        """)

def save_run(run):
    init_db()
    with _conn() as c:
        c.execute(
            "INSERT INTO runs (timestamp, payload) VALUES (?, ?)",
            (datetime.utcnow().isoformat(), json.dumps(run))
        )
        c.commit()

def load_runs(limit=50):
    init_db()
    with _conn() as c:
        rows = c.execute(
            "SELECT timestamp, payload FROM runs ORDER BY id DESC LIMIT ?",
            (limit,)
        ).fetchall()

    return [
        {"timestamp": t, "data": json.loads(p)}
        for t, p in rows
    ]
