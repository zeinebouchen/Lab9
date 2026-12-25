class Produit:
    def __init__(self, nom, prix, id=None):
        if not nom.strip():
            raise ValueError("Nom obligatoire")
        if not prix >= 0:
            raise ValueError("Prix invalide")
        self.id, self.nom, self.prix = id, nom.strip(), float(prix)

    def __str__(self):
        return f"[{self.id}] {self.nom} : {self.prix:.2f} DH"


class Client:
    def __init__(self, nom, email, id=None):
        if not nom.strip() or "@" not in email:
            raise ValueError("Nom ou email invalide")
        self.id, self.nom, self.email = id, nom.strip(), email.strip()

    def __str__(self):
        return f"[{self.id}] {self.nom} <{self.email}>"