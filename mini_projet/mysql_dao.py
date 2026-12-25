from getpass import getpass

import mysql.connector

from models import Client, Produit

Erreur = mysql.connector.Error


class DAO:
    def __init__(self):
        self.cnx = mysql.connector.connect(
            host="localhost", user="root",
            password=getpass("Mot de passe MySQL : "),
            autocommit=True, connection_timeout=5)
        self._executer("CREATE DATABASE IF NOT EXISTS boutique")
        self._executer("USE boutique")
        self._executer("""CREATE TABLE IF NOT EXISTS produits (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nom VARCHAR(100) NOT NULL, prix DECIMAL(10,2) NOT NULL)""")
        self._executer("""CREATE TABLE IF NOT EXISTS clients (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nom VARCHAR(100) NOT NULL, email VARCHAR(150) NOT NULL UNIQUE)""")

    def _executer(self, sql, params=()):
        cur = self.cnx.cursor()
        try:
            cur.execute(sql, params)
            return cur.fetchall() if cur.with_rows else []
        finally:
            cur.close()

    def ajouter_produit(self, p):
        self._executer(
            "INSERT INTO produits (nom, prix) VALUES (%s, %s)", (p.nom, p.prix))

    def ajouter_client(self, c):
        self._executer(
            "INSERT INTO clients (nom, email) VALUES (%s, %s)", (c.nom, c.email))

    def lister_produits(self):
        lignes = self._executer("SELECT id, nom, prix FROM produits")
        return [Produit(nom, float(prix), id) for id, nom, prix in lignes]

    def lister_clients(self):
        lignes = self._executer("SELECT id, nom, email FROM clients")
        return [Client(nom, email, id) for id, nom, email in lignes]

    def rechercher_client(self, email):
        lignes = self._executer(
            "SELECT id, nom, email FROM clients WHERE email = %s", (email,))
        if not lignes:
            return None
        id, nom, email = lignes[0]
        return Client(nom, email, id)

    def modifier_prix(self, id, prix):
        if not prix >= 0:
            raise ValueError("Prix invalide")
        if not self._executer("SELECT id FROM produits WHERE id = %s", (id,)):
            return False
        self._executer("UPDATE produits SET prix = %s WHERE id = %s", (prix, id))
        return True

    def fermer(self):
        self.cnx.close()