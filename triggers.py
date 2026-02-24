from database import connect_db

def create_triggers():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.executescript("""

    CREATE TRIGGER IF NOT EXISTS after_insert_employe
    AFTER INSERT ON employe
    BEGIN
    INSERT INTO audit_employe
    (type_action, date_action, matricule, nom, salaire_ancien, salaire_nouv, user)
    VALUES
    ('AJOUT', datetime('now'), NEW.matricule, NEW.nom, NULL, NEW.salaire, 'SYSTEM');
    END;

    CREATE TRIGGER IF NOT EXISTS after_update_employe
    AFTER UPDATE ON employe
    BEGIN
    INSERT INTO audit_employe
    (type_action, date_action, matricule, nom, salaire_ancien, salaire_nouv, user)
    VALUES
    ('MODIFICATION', datetime('now'), NEW.matricule, NEW.nom, OLD.salaire, NEW.salaire, 'SYSTEM');
    END;

    CREATE TRIGGER IF NOT EXISTS after_delete_employe
    AFTER DELETE ON employe
    BEGIN
    INSERT INTO audit_employe
    (type_action, date_action, matricule, nom, salaire_ancien, salaire_nouv, user)
    VALUES
    ('SUPPRESSION', datetime('now'), OLD.matricule, OLD.nom, OLD.salaire, NULL, 'SYSTEM');
    END;

    """)

    conn.commit()
    conn.close()