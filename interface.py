from tkinter import *
from tkinter import ttk, messagebox
from crud import *
from database import connect_db


def lancer_interface():
    root = Tk()
    root.title("Gestion des Employés")
    root.geometry("1100x700")
    root.configure(bg="#f4f6f9")

    style = ttk.Style()
    style.theme_use("clam")

    # ============================
    # FRAME FORMULAIRE
    # ============================

    frame_form = Frame(root, bg="white", padx=20, pady=20)
    frame_form.pack(pady=10, fill=X)

    Label(frame_form, text="Matricule", bg="white").grid(row=0, column=0, padx=10, pady=5)
    matricule_entry = Entry(frame_form)
    matricule_entry.grid(row=0, column=1, padx=10)

    Label(frame_form, text="Nom", bg="white").grid(row=0, column=2, padx=10)
    nom_entry = Entry(frame_form)
    nom_entry.grid(row=0, column=3, padx=10)

    Label(frame_form, text="Salaire", bg="white").grid(row=0, column=4, padx=10)
    salaire_entry = Entry(frame_form)
    salaire_entry.grid(row=0, column=5, padx=10)

    # ============================
    # VALIDATION
    # ============================

    def verifier_champs():
        if matricule_entry.get() == "" or nom_entry.get() == "" or salaire_entry.get() == "":
            messagebox.showerror("Erreur", "Tous les champs sont obligatoires")
            return False
        try:
            float(salaire_entry.get())
        except:
            messagebox.showerror("Erreur", "Salaire invalide")
            return False
        return True

    # ============================
    # CRUD
    # ============================

    def ajouter():
        # s'assurer que le champ matricule est modifiable pour un ajout
        matricule_entry.config(state='normal', bg='white')
        if verifier_champs():
            try:
                ajouter_employe(
                    matricule_entry.get(),
                    nom_entry.get(),
                    float(salaire_entry.get())
                )
                messagebox.showinfo("Succès", "Employé ajouté avec succès")
                nettoyer()
                afficher()
            except:
                messagebox.showerror("Erreur", "Matricule déjà existant")

    def modifier():
        if verifier_champs():
            modifier_employe(
                matricule_entry.get(),
                nom_entry.get(),
                float(salaire_entry.get())
            )
            messagebox.showinfo("Succès", "Employé modifié")
            nettoyer()
            afficher()

    def supprimer():
        if matricule_entry.get() == "":
            messagebox.showerror("Erreur", "Sélectionnez un employé")
            return
        supprimer_employe(matricule_entry.get())
        messagebox.showinfo("Succès", "Employé supprimé")
        nettoyer()
        afficher()

    def nettoyer():
        # réactiver et remettre l'apparence normale du champ matricule
        matricule_entry.config(state='normal', bg='white')
        matricule_entry.delete(0, END)
        nom_entry.delete(0, END)
        salaire_entry.delete(0, END)

    # ============================
    # BOUTONS
    # ============================

    frame_btn = Frame(root, bg="#f4f6f9")
    frame_btn.pack(pady=10)

    Button(frame_btn, text="Ajouter", bg="#28a745", fg="white", width=15, command=ajouter).grid(row=0, column=0, padx=10)
    Button(frame_btn, text="Modifier", bg="#ffc107", width=15, command=modifier).grid(row=0, column=1, padx=10)
    Button(frame_btn, text="Supprimer", bg="#dc3545", fg="white", width=15, command=supprimer).grid(row=0, column=2, padx=10)
    Button(frame_btn, text="Actualiser", width=15, command=lambda: afficher()).grid(row=0, column=3, padx=10)

    # ============================
    # TABLE EMPLOYES
    # ============================

    frame_table = Frame(root)
    frame_table.pack(pady=10, fill=BOTH, expand=True)

    tree = ttk.Treeview(frame_table, columns=("Matricule", "Nom", "Salaire"), show="headings")
    tree.heading("Matricule", text="Matricule")
    tree.heading("Nom", text="Nom")
    tree.heading("Salaire", text="Salaire")
    tree.pack(side=LEFT, fill=BOTH, expand=True)

    scrollbar = Scrollbar(frame_table, command=tree.yview)
    scrollbar.pack(side=RIGHT, fill=Y)
    tree.config(yscrollcommand=scrollbar.set)

    # Sélection automatique
    def selection(event):
        selected = tree.focus()
        values = tree.item(selected, 'values')
        if values:
            # activer temporairement pour remplir puis désactiver pour empêcher modification
            matricule_entry.config(state='normal')
            matricule_entry.delete(0, END)
            matricule_entry.insert(0, values[0])
            matricule_entry.config(state='disabled', disabledbackground='#e9e9e9')
            nom_entry.delete(0, END)
            nom_entry.insert(0, values[1])
            salaire_entry.delete(0, END)
            salaire_entry.insert(0, values[2])

    tree.bind("<ButtonRelease-1>", selection)

    # ============================
    # TABLE AUDIT
    # ============================

    frame_audit = Frame(root)
    frame_audit.pack(pady=10, fill=BOTH, expand=True)

    audit_tree = ttk.Treeview(frame_audit,
                              columns=("Type", "Date", "Matricule", "Nom", "Ancien Salaire", "Nouveau Salaire"),
                              show="headings")

    for col in ("Type", "Date", "Matricule", "Nom", "Ancien Salaire", "Nouveau Salaire"):
        audit_tree.heading(col, text=col)

    audit_tree.pack(fill=BOTH, expand=True)

    compteur_label = Label(root, text="", font=("Arial", 12, "bold"), bg="#f4f6f9")
    compteur_label.pack(pady=10)

    # ============================
    # AFFICHAGE
    # ============================

    def afficher():
        for row in tree.get_children():
            tree.delete(row)

        for row in audit_tree.get_children():
            audit_tree.delete(row)

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM employe")
        for row in cursor.fetchall():
            tree.insert("", END, values=row)

        cursor.execute("SELECT type_action, date_action, matricule, nom, salaire_ancien, salaire_nouv FROM audit_employe")
        for row in cursor.fetchall():
            audit_tree.insert("", END, values=row)

        cursor.execute("SELECT COUNT(*) FROM audit_employe WHERE type_action='AJOUT'")
        insert_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM audit_employe WHERE type_action='MODIFICATION'")
        update_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM audit_employe WHERE type_action='SUPPRESSION'")
        delete_count = cursor.fetchone()[0]

        compteur_label.config(
            text=f"Total Ajouts: {insert_count}   |   Modifications: {update_count}   |   Suppressions: {delete_count}"
        )

        conn.close()

    afficher()
    root.mainloop()