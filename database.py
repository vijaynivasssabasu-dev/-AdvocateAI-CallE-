import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "../advocate_ai.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        # Users table: stores verified phone numbers
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                phone_number TEXT PRIMARY KEY,
                verified BOOLEAN DEFAULT 0,
                verified_at TEXT
            )
        """)
        # Disputes table: stores the details of each complaint
        conn.execute("""
            CREATE TABLE IF NOT EXISTS disputes (
                call_id TEXT PRIMARY KEY,
                user_phone TEXT,
                company_name TEXT,
                order_id TEXT,
                problem_description TEXT,
                desired_outcome TEXT,
                user_locale TEXT,
                status TEXT,
                created_at TEXT,
                FOREIGN KEY (user_phone) REFERENCES users (phone_number)
            )
        """)
        # Call Events table: stores the logs of the conversation
        conn.execute("""
            CREATE TABLE IF NOT EXISTS call_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                call_id TEXT,
                event_type TEXT,
                detail TEXT,
                timestamp TEXT,
                FOREIGN KEY (call_id) REFERENCES disputes (call_id)
            )
        """)
        conn.commit()

# Initialize database on module load
init_db()
