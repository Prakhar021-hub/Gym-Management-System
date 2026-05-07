import sqlite3

conn = sqlite3.connect("gym.db", check_same_thread=False)
c = conn.cursor()

def init_db():
    c.execute('''
    CREATE TABLE IF NOT EXISTS members (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT,
        start_date TEXT,
        duration INTEGER,
        total_pause_days INTEGER DEFAULT 0,
        pause_start TEXT,
        is_paused INTEGER DEFAULT 0,
        fee_paid INTEGER DEFAULT 1,
        amount_paid INTEGER DEFAULT 0
    )
    ''')

    c.execute('''
    CREATE TABLE IF NOT EXISTS admin (
        username TEXT,
        password TEXT
    )
    ''')

    conn.commit()