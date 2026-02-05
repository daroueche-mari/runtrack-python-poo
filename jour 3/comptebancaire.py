class Comptebancaire:
    def __init__(self):
        self._numerocompte_ = 104563
        self._nom_ = ""
        self._prenom_ = ""
        self._solde_ = 0
        self.decouvert = True or False

    # POUR L'AUTORISATION DU DECOUVERT
    def autoriser(self):
        self.decouvert = True
        return self.decouvert

    # POUR LE COMPTE
    def numcompte(self):
        return self._numerocompte_

    def soldecompte(self):
        return self._solde_

    # POUR LES VIREMENTS
    def montantversement(self):
        return 150

    def versement(self):
        envoi = self._solde_ + self.montantversement()
        return envoi

    def soldeAV(self):
        return self.versement()

    # POUR LES RETRAITS
    def montantretrait(self):
        return 200

    def retrait(self):
        retrait = 200
        operation = self.versement() - retrait
        return operation

    def soldeAR(self):
        return self.retrait()

    # POUR LE CHANGEMENT DE NOM ET PRENOM
    def changenom(self):
        if self._nom_ == "":
            self._nom_ = "JUS DE"
            return self._nom_

    def changeprenom(self):
        if self._prenom_ == "":
            self._prenom_ = "Pomme"
            return self._prenom_

    # POUR L'ARGIOS
    def frais():
        return 0

    def agios(self):
        if self.soldeAR or self.soldeAV < 0:
            self.frais = 50
            return self.frais

    def soldeAF(self):
        newsolde = self.soldeAR() - self.agios()
        return newsolde

    # POUR LES VIREMENTS
    def virement(self):
        action = self.soldeAF() + self.montantvirement()
        return action

    def montantvirement(self):
        return 100

    def soldeAVRM(self):
        return self.virement()

    # POUR L'AFFICHAGE DES INFORMATIONS DU COMPTE
    def show(self):
        return (
            "NOM :",
            self.changenom(),
            "PRENOM :",
            self.changeprenom(),
            "ID :",
            self.numcompte(),
            "DECOUVERT :",
            self.autoriser(),
            "SOLDE :",
            self.soldecompte(),
        )


# INSTANCIER TESTEA
testea = Comptebancaire()
print("---Information du titulaire---")
print(testea.show())
print("---Versement---")
print("Quel est le montant du versement ? :", testea.montantversement())
print("Solde après versement :", testea.soldeAV())
print("---Retrait---")
print("Quel est le montant du retrait ? :", testea.montantretrait())
print("Solde après retrait :", testea.soldeAR())
print("---Notification Argios---")
print(
    "Vous avez des frais de :",
    testea.agios(),
    "\n" "Solde après les frais :",
    testea.soldeAF(),
)
print("---Virement---")
print("Vers quel compte souhaitez vous faire ce virement ? :", testea.numcompte())
print("Quel est le montant de votre virement :", testea.montantvirement())
print("Notification ! :)")
print("Virement reçu, nouveau solde :", testea.soldeAVRM())
