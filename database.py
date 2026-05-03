import sqlite3
from datetime import datetime

conn = sqlite3.connect("attendance.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    date TEXT,
    in_time TEXT,
    out_time TEXT
)
""")

def mark_attendance(name):
    today = str(datetime.now().date())
    now_time = str(datetime.now().time())

    cursor.execute("SELECT * FROM attendance WHERE name=? AND date=?", (name, today))
    record = cursor.fetchone()

    if record is None:
        # First entry → IN
        cursor.execute("INSERT INTO attendance(name, date, in_time) VALUES (?, ?, ?)",
                       (name, today, now_time))
        conn.commit()
        print(f"{name} IN marked")

    else:
        # Update OUT only if not already set
        if record[4] is None:
            cursor.execute("UPDATE attendance SET out_time=? WHERE name=? AND date=?",
                           (now_time, name, today))
            conn.commit()
            print(f"{name} OUT marked")