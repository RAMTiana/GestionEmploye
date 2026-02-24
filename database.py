import sqlite3

def connect_db():
    conn = sqlite3.connect("gestion_employe.db")
    return conn

def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employe(
        matricule TEXT PRIMARY KEY,
        nom TEXT,
        salaire REAL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS audit_employe(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        type_action TEXT,
        date_action TEXT,
        matricule TEXT,
        nom TEXT,
        salaire_ancien REAL,
        salaire_nouv REAL,
        user TEXT
    )
    """)

    conn.commit()
    conn.close()