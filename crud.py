from database import connect_db

def ajouter_employe(matricule, nom, salaire):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO employe VALUES (?, ?, ?)",
                   (matricule, nom, salaire))
    conn.commit()
    conn.close()

def modifier_employe(matricule, nom, salaire):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE employe SET nom=?, salaire=? WHERE matricule=?",
                   (nom, salaire, matricule))
    conn.commit()
    conn.close()

def supprimer_employe(matricule):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM employe WHERE matricule=?",
                   (matricule,))
    conn.commit()
    conn.close()