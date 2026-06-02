import sqlite3, json, os, time

DB = os.path.join(os.path.dirname(__file__), "runs.db")


def conn():
    return sqlite3.connect(DB)


def init():
    c = conn()
    c.execute("""
    CREATE TABLE IF NOT EXISTS runs (
        id TEXT PRIMARY KEY,
        data TEXT,
        timestamp REAL
    )
    """)
    c.commit()
    c.close()


def save(run_id, data):
    c = conn()
    c.execute(
        "REPLACE INTO runs VALUES (?,?,?)",
        (run_id, json.dumps(data), time.time())
    )
    c.commit()
    c.close()


def load(run_id):
    c = conn()
    row = c.execute(
        "SELECT data FROM runs WHERE id=?",
        (run_id,)
    ).fetchone()
    c.close()

    return json.loads(row[0]) if row else None


def list_runs():
    c = conn()
    rows = c.execute(
        "SELECT id FROM runs ORDER BY timestamp DESC"
    ).fetchall()
    c.close()

    return [r[0] for r in rows]
