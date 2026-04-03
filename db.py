import sqlite3

DB_FILE = "contacts.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY,
            name TEXT,
            email TEXT UNIQUE,
            type TEXT, -- 'developer' or 'hiring_manager'
            company TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def add_contact(name, email, contact_type, company):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    try:
        c.execute("INSERT INTO contacts (name, email, type, company) VALUES (?, ?, ?, ?)",
                  (name, email, contact_type, company))
        conn.commit()
    except sqlite3.IntegrityError:
        print(f"Contact {email} already exists in the database.")
        return False
    finally:
        conn.close()
    return True

def is_contacted(email):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT id FROM contacts WHERE email = ?", (email,))
    result = c.fetchone()
    conn.close()
    return result is not None
