class Personnage:
    def __init__(self):
        self.nom = ""
        self.vie = 100

    def choixattaque(self):
        return self.redlaser()

    def attaquer(self):
        if self.choixattaque() == self.redlaser():
            return self.vie - self.redlaser()
        elif self.bluelaser():
            return self.vie - self.bluelaser()

    def redlaser(self):
        return 5

    def bluelaser(self):
        return 10

    def show(self):
        return self.attaquer()


bot = Personnage()
print(bot.show())


class Jeu:
    def __init__(self):
        self.niveau = ""
        self.joueur = 0
        self.ennemie = 0

    def choisirNiveau(self):
        nombre = [1, 2, 3]
        while True:
            try:
                choisir = int(input("Choisir la difficulté : "))
                if choisir in nombre:
                    return choisir
                else:
                    print("Erreur : le chiffre doit etre entre 1 et 3")
            except ValueError:
                print("Veuillez choisir un chiffre entre 1 et 3")

    def lancerJeu(self):
        if self.choisirNiveau() == 1:
            self.joueur = 300
            self.ennemie = 250
            return self.joueur, self.ennemie, "Facile"
        if self.choisirNiveau() == 2:
            self.joueur = 200
            self.ennemie = 230
            return self.joueur, self.ennemie, "Normal"
        if self.choisirNiveau() == 3:
            self.joueur = 100
            self.ennemie = 300
            return self.joueur, self.ennemie, "Difficile"

    def showgame(self):
        return self.choisirNiveau(), self.lancerJeu()


botjoueur = Jeu()
print("1 Facile | 2 Normal | 3 Difficile")
print(botjoueur.showgame())
print("1 Facile | 2 Normal | 3 Difficile")
botennemie = Jeu()
print(botennemie.showgame())
