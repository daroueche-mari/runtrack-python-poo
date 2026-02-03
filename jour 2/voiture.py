class Voiture:
    def __init__(self):
        self._marque_ = ""
        self._modele_ = ""
        self._annee_ = 0
        self._km_ = 0
        self.en_marche = False
        self._reservoir_ = 50

    def demarrer(self):
        if self._verifierplein_() > 5:
            self.en_marche = True
            return "La voiture est en marche"
        else:
            return False

    def _verifierplein_(self):
        return self._reservoir_

    def changemarque(self):
        if self._marque_ == "":
            self._marque_ = "Audi"
        return self._marque_

    def changemodel(self):
        if self._modele_ == "":
            self._modele_ = "RS3"
        return self._modele_

    def changeannee(self):
        if self._annee_ == 0:
            self._annee_ = 2026
        return self._annee_

    def set_km(self):
        if self._km_ == 0:
            self._km_ = 5000
        return self._km_

    def arreter(self):
        if self._reservoir_ <= 0:
            self.en_marche = False
            return "La voiture est arreté"
        return "La voiture a encore de l'essence"
    
    def afficher(self):
        return (
            self.demarrer(),
            self.changemarque(),
            self.changemodel(),
            self.changeannee(),
            self.set_km(),
            self.arreter(),
        )


voiturea = Voiture()
print("Information :")
print(*voiturea.afficher(), sep="\n")
