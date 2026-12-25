import sqlite3

from models import Client, Produit

Erreur = sqlite3.Error


class DAO:
    def __init__(self):
        self.cnx = sqlite3.connect("boutique.db")
        with self.cnx:
            self.cnx.execute("""CREATE TABLE IF NOT EXISTS produits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL, prix REAL NOT NULL)""")
            self.cnx.execute("""CREATE TABLE IF NOT EXISTS clients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL, email TEXT NOT NULL UNIQUE)""")

    def ajouter_produit(self, p):
        with self.cnx:  # commit ou rollback automatique
            self.cnx.execute(
                "INSERT INTO produits (nom, prix) VALUES (?, ?)", (p.nom, p.prix))

    def ajouter_client(self, c):
        with self.cnx:
            self.cnx.execute(
                "INSERT INTO clients (nom, email) VALUES (?, ?)", (c.nom, c.email))

    def lister_produits(self):
        lignes = self.cnx.execute("SELECT id, nom, prix FROM produits")
        return [Produit(nom, prix, id) for id, nom, prix in lignes]

    def lister_clients(self):
        lignes = self.cnx.execute("SELECT id, nom, email FROM clients")
        return [Client(nom, email, id) for id, nom, email in lignes]

    def rechercher_client(self, email):
        ligne = self.cnx.execute(
            "SELECT id, nom, email FROM clients WHERE email = ?", (email,)).fetchone()
        return Client(ligne[1], ligne[2], ligne[0]) if ligne else None

    def modifier_prix(self, id, prix):
        if not prix >= 0:
            raise ValueError("Prix invalide")
        with self.cnx:
            cur = self.cnx.execute(
                "UPDATE produits SET prix = ? WHERE id = ?", (prix, id))
        return cur.rowcount > 0

    def fermer(self):
        self.cnx.close()