import sqlite3

# Connexion base de données
conn = sqlite3.connect("gestion_employe.db")
cursor = conn.cursor()

# Création table employe
cursor.execute("""
CREATE TABLE IF NOT EXISTS employe(
    matricule TEXT PRIMARY KEY,
    nom TEXT,
    salaire REAL
)
""")

# Création table audit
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
print("Base de données créée avec succès")