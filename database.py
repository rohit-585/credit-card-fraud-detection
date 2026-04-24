import sqlite3
import json
from datetime import datetime

def get_connection():
    return sqlite3.connect("fraud_history.db")

def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            result      TEXT,
            confidence  REAL,
            input_data  TEXT,
            created_at  TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_transaction(result, confidence, input_data):
    init_db()
    conn = get_connection()
    conn.execute("""
        INSERT INTO transactions (result, confidence, input_data, created_at)
        VALUES (?, ?, ?, ?)
    """, (result, confidence,
          json.dumps(input_data),
          datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()

def get_history():
    init_db()
    conn = get_connection()
    rows = conn.execute("""
        SELECT id, result, confidence, created_at 
        FROM transactions 
        ORDER BY id DESC 
        LIMIT 20
    """).fetchall()
    conn.close()
    return rows