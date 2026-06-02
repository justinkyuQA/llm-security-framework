import sqlite3
import json
import os

DB_PATH = os.path.expanduser("~/llm-security-framework/reports/llmsec.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS experiments (
        id TEXT PRIMARY KEY,
        timestamp TEXT,
        dataset TEXT,
        metrics TEXT,
        raw TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_experiment(exp: dict):
    init_db()

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("""
    INSERT INTO experiments VALUES (?, ?, ?, ?, ?)
    """, (
        exp["run_id"],
        exp["timestamp"],
        exp["dataset"],
        json.dumps(exp["metrics"]),
        json.dumps(exp)
    ))

    conn.commit()
    conn.close()


def get_all():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("SELECT * FROM experiments")
    rows = c.fetchall()

    conn.close()
    return rows
