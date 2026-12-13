
class CompteBancaire:
    def __init__(self, titulaire, solde_initial=0):
        self._titulaire = titulaire
        self.__solde = solde_initial

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
        else:
            print("Montant invalide.")

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
        else:
            print("Fonds insuffisants ou montant invalide.")

    @property
    def solde(self):
        return self.__solde

    def __str__(self):
        return (
            f"Titulaire : {self._titulaire}, "
            f"Solde : {self.solde} €"
        )


# Programme principal et tests
if __name__ == "__main__":

    compte = CompteBancaire("Ali", 1000)

    # Test du dépôt
    compte.deposer(200)
    assert compte.solde == 1200

    # Test du retrait
    compte.retirer(150)
    assert compte.solde == 1050

    # Test d'un dépôt invalide
    compte.deposer(-100)
    assert compte.solde == 1050

    # Test d'un retrait supérieur au solde
    compte.retirer(2000)
    assert compte.solde == 1050

    # Affichage du compte
    print(compte)
    print("Solde accessible (lecture) :", compte.solde)

    # Test de l'encapsulation : modification interdite
    try:
        compte.solde = 500
        assert False, "La modification directe du solde devrait être interdite."
    except AttributeError:
        print("Test réussi : le solde ne peut pas être modifié directement.")

    print("\nTous les tests de l'exercice 1 sont réussis.")
