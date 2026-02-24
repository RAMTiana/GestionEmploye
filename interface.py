from tkinter import *
from tkinter import ttk, messagebox
from crud import *
from database import connect_db

def lancer_interface():
    root = Tk()
    root.title("Gestion des Employés")
    root.geometry("800x600")

    Label(root, text="Matricule").pack()
    matricule_entry = Entry(root)
    matricule_entry.pack()

    Label(root, text="Nom").pack()
    nom_entry = Entry(root)
    nom_entry.pack()

    Label(root, text="Salaire").pack()
    salaire_entry = Entry(root)
    salaire_entry.pack()

    def ajouter():
        try:
            ajouter_employe(
                matricule_entry.get(),
                nom_entry.get(),
                float(salaire_entry.get())
            )
            messagebox.showinfo("Succès", "Employé ajouté")
            afficher()
        except:
            messagebox.showerror("Erreur", "Matricule existe déjà")

    def modifier():
        modifier_employe(
            matricule_entry.get(),
            nom_entry.get(),
            float(salaire_entry.get())
        )
        messagebox.showinfo("Succès", "Employé modifié")
        afficher()

    def supprimer():
        supprimer_employe(matricule_entry.get())
        messagebox.showinfo("Succès", "Employé supprimé")
        afficher()

    Button(root, text="Ajouter", command=ajouter).pack()
    Button(root, text="Modifier", command=modifier).pack()
    Button(root, text="Supprimer", command=supprimer).pack()

    tree = ttk.Treeview(root, columns=("Matricule", "Nom", "Salaire"), show="headings")
    tree.heading("Matricule", text="Matricule")
    tree.heading("Nom", text="Nom")
    tree.heading("Salaire", text="Salaire")
    tree.pack()

    compteur_label = Label(root, text="")
    compteur_label.pack()

    def afficher():
        for row in tree.get_children():
            tree.delete(row)

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM employe")
        for row in cursor.fetchall():
            tree.insert("", END, values=row)

        cursor.execute("SELECT COUNT(*) FROM audit_employe WHERE type_action='AJOUT'")
        insert_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM audit_employe WHERE type_action='MODIFICATION'")
        update_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM audit_employe WHERE type_action='SUPPRESSION'")
        delete_count = cursor.fetchone()[0]

        compteur_label.config(
            text=f"Inserts: {insert_count} | Updates: {update_count} | Deletes: {delete_count}"
        )

        conn.close()

    afficher()
    root.mainloop()