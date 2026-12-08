import sqlite3

DB = "osint.db"

def init():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS users (
        tg_id INTEGER PRIMARY KEY,
        ref_by INTEGER DEFAULT 0,
        refs INTEGER DEFAULT 0,
        paid INTEGER DEFAULT 0
    )""")
    conn.commit()
    conn.close()

def get_user(tg_id):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE tg_id=?", (tg_id,))
    row = c.fetchone()
    if not row:
        c.execute("INSERT INTO users (tg_id) VALUES (?)", (tg_id,))
        conn.commit()
        c.execute("SELECT * FROM users WHERE tg_id=?", (tg_id,))
        row = c.fetchone()
    conn.close()
    return row

def set_ref(user_id, ref_id):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("UPDATE users SET ref_by=? WHERE tg_id=? AND ref_by=0", (ref_id, user_id))
    conn.commit()
    c.execute("SELECT COUNT(*) FROM users WHERE ref_by=?", (ref_id,))
    count = c.fetchone()[0]
    c.execute("UPDATE users SET refs=? WHERE tg_id=?", (count, ref_id))
    conn.commit()
    conn.close()

def set_paid(user_id):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("UPDATE users SET paid=1 WHERE tg_id=?", (user_id,))
    conn.commit()
    conn.close()
