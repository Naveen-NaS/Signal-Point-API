import sqlite3
import os

DB_DIR = "data"
DB_PATH = os.path.join(DB_DIR, "signals.db")

def init_db():
    os.makedirs(DB_DIR, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        with open("schema.sql", "r") as f:
            schema = f.read()
        conn.executescript(schema)
    print(f"✅ Database initialized at: {DB_PATH}")

if __name__ == "__main__":
    init_db()
