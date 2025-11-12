import sqlite3
import os

DB_PATH = os.path.join("data", "signals.db")

def clear_signals():
    if not os.path.exists(DB_PATH):
        print("⚠️ Database file not found.")
        return
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("DELETE FROM signals")
        conn.commit()
    print("🧹 All entries cleared from 'signals' table.")

if __name__ == "__main__":
    clear_signals()
