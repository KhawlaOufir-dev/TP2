
class CompteBancaire:
    def __init__(self, solde_initial=0.0):
        self.__solde = solde_initial

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant

    def get_solde(self):
        return self.__solde


class Client:
    def __init__(self, nom):
        self.nom = nom
        self.compte = CompteBancaire()

    def afficher(self):
        print(
            f"Client : {self.nom}, "
            f"Solde : {self.compte.get_solde()}€"
        )


# Programme principal et tests
if __name__ == "__main__":

    cli = Client("Yassir")

    # Vérification de la création du compte
    assert cli.compte.get_solde() == 0.0

    # Test du dépôt
    cli.compte.deposer(300)
    assert cli.compte.get_solde() == 300.0

    # Test du retrait
    cli.compte.retirer(50)
    assert cli.compte.get_solde() == 250.0

    # Test d'un retrait invalide
    cli.compte.retirer(500)
    assert cli.compte.get_solde() == 250.0

    # Affichage du client et de son compte
    cli.afficher()

    print("\nTous les tests de l'exercice 2 sont réussis.")
