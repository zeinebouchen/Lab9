from importlib import import_module

from models import Client, Produit

MENU = """
=== Boutique Zenyra ===
1. Ajouter un produit      4. Lister les clients
2. Ajouter un client       5. Rechercher un client
3. Lister les produits     6. Modifier un prix
0. Quitter"""


def menu(dao, Erreur):
    while True:
        print(MENU)
        choix = input("Choix : ")
        try:
            if choix == "1":
                dao.ajouter_produit(Produit(input("Nom : "), float(input("Prix : "))))
                print("Produit ajouté")
            elif choix == "2":
                dao.ajouter_client(Client(input("Nom : "), input("Email : ")))
                print("Client ajouté")
            elif choix == "3":
                print(*(dao.lister_produits() or ["Aucun produit"]), sep="\n")
            elif choix == "4":
                print(*(dao.lister_clients() or ["Aucun client"]), sep="\n")
            elif choix == "5":
                print(dao.rechercher_client(input("Email : ")) or "Introuvable")
            elif choix == "6":
                ok = dao.modifier_prix(int(input("ID : ")), float(input("Prix : ")))
                print("Prix modifié" if ok else "Produit introuvable")
            elif choix == "0":
                break
            else:
                print("Choix invalide")
        except ValueError as e:
            print(f"Saisie invalide : {e}")
        except Erreur as e:
            print(f"Erreur base de données : {e}")

if __name__ == "__main__":
    base = input("Base (1 = SQLite, 2 = MySQL) : ")
    try:
        module = import_module("mysql_dao" if base == "2" else "sqlite_dao")
    except ImportError as e:
        print(f"Module manquant : {e}")
    else:
        try:
            dao = module.DAO()
        except module.Erreur as e:
            print(f"Base non accessible : {e}")
        else:
            try:
                menu(dao, module.Erreur)
            finally:
                dao.fermer()