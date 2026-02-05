class Personne:
    def __init__(self):
        self._nom_ = ""
        self._age_ = 0
        self._ville_ = ""

    # INFORMATION CONCERNANT JOHN
    def ajoutJohn(self):
        if self._nom_ == "":
            self._nom_ = "John"
        return self._nom_

    def ageJohn(self):
        if self._age_ == 0:
            self._age_ = 45
        return self._age_

    def villeJohn(self):
        if self._ville_ == "":
            self._ville_ = "Paris"
        return self._ville_

    # INFORMATION CONCERNANT MYRTILLE
    def ajoutMyrtille(self):
        if self._nom_ == "John":
            self._nom_ = "Myrtille"
        return self._nom_

    def ageMyrtille(self):
        if self._age_ == 45:
            self._age_ = 4
        return self._age_

    def villeMyrtille(self):
        if self._ville_ == "Paris":
            self._ville_ = "Paris"
        return self._ville_

    # INFORMATION CONCERNANT CHLOE
    def ajoutChloe(self):
        if self._nom_ == "Myrtille":
            self._nom_ = "Chloé"
        return self._nom_

    def ageChloe(self):
        if self._age_ == 4:
            self._age_ = 18
        return self._age_

    def villeChloe(self):
        if self._ville_ == "Paris":
            self._ville_ = "Marseille"
        return self._ville_


# INSTANCIER HUMAIN A-B-C
humaina = Personne()
print(
    humaina.ajoutJohn(),
    ",",
    humaina.ageJohn(),
    "ans",
    ",",
    "habitant à",
    humaina.villeJohn(),
)
humainb = Personne()
print(
    humaina.ajoutMyrtille(),
    ",",
    humaina.ageMyrtille(),
    "ans",
    ",",
    "habitant à",
    humaina.villeMyrtille(),
)
humainc = Personne()
print(
    humaina.ajoutChloe(),
    ",",
    humaina.ageChloe(),
    "ans",
    ",",
    "habitant à",
    humaina.villeChloe(),
)


class Ville:
    def __init__(self):
        self._ville_ = 1000000
        self.ville_ = 861635
        self.ville = "Paris", 1000000
        self._ville = "Marseille", 861635

    # AFFICHER PARIS
    def showparis(self):
        return self.ville

    # AFFICHER MARSEILLE
    def showmarseille(self):
        return self._ville

    # AJOUT DE POPULATION POUR PARIS
    def ajouterPopulation(self):
        self._ville_ += 2
        return self._ville_

    # AJOUT DE POPULATION POUR MARSEILLE
    def ajouterPopulationAgain(self):
        self.ville_ += 1
        return self.ville_


# INSTANCIER O
o = Ville()
print("Population de la ville de Paris : ", o.showparis())
print("Population de la ville de Marseille : ", o.showmarseille())
print(
    "Mise à jour de la population de la ville de Paris",
    o.ajouterPopulation(),
    "habitants",
)
print(
    "Mise à jour de la population de la ville de Marseille",
    o.ajouterPopulationAgain(),
    "habitants",
)
