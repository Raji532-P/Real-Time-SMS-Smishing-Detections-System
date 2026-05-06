import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect("sms_logs.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        sender TEXT,
        message TEXT UNIQUE,
        risk_score INTEGER,
        classification TEXT,
        timestamp TEXT
    )
    """)

    conn.commit()
    conn.close()
def insert_message(sender, message, risk_score, classification):
    conn = sqlite3.connect("sms_logs.db")
    cursor = conn.cursor()

    try:
        cursor.execute("""
        INSERT INTO messages (sender, message, risk_score, classification, timestamp)
        VALUES (?, ?, ?, ?, ?)
        """, (sender, message, risk_score, classification, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        
        conn.commit()

    except sqlite3.IntegrityError:
        # Duplicate message ignored
        pass

    conn.close()