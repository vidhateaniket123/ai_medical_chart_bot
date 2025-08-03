import sqlite3

def init_db():
    conn = sqlite3.connect("health.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS health_data
                 (date TEXT, symptom TEXT, value TEXT)''')
    conn.commit()
    conn.close()

def save_data(date, symptom, value):
    conn = sqlite3.connect("health.db")
    c = conn.cursor()
    c.execute("INSERT INTO health_data VALUES (?, ?, ?)", (date, symptom, value))
    conn.commit()
    conn.close()
