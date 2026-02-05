class Joueur:
    def __init__(self):
        self.nom = ""
        self.numero = 0
        self.position = ""
        self.butmarquer = 0
        self.passedecisive = 0
        self.cartonjaune = 0
        self.cartonrouge = 0

    def marquerunBut(self):
        if self.butmarquer == 0:
            self.butmarquer = 15
            return self.butmarquer

    def effectuerUnePasseDecisive(self):
        if self.passedecisive == 0:
            self.passedecisive = 8
            return self.passedecisive

    def recevoirUnCartonJaune(self):
        if self.cartonjaune == 0:
            self.cartonjaune = 3
            return self.cartonjaune

    def recevoirUnCartonRouge(self):
        if self.cartonrouge == 0:
            self.cartonrouge = 0
            return self.cartonrouge

    def afficherStatistiques(self):
        return (
            self.marquerunBut(),
            self.effectuerUnePasseDecisive(),
            self.recevoirUnCartonJaune(),
            self.recevoirUnCartonRouge(),
        )


joueura = Joueur()
print(joueura.afficherStatistiques())


class Equipe:
    def __init__(self):
        self.nomteam = ""
        self.listejoueur = []

    def ajouterJoueur(self):
        return self.listejoueur.append(joueura)

    def AfficherStatistiquesJoueurs(self):
        return self.AfficherStatistiquesJoueurs()

    def mettreAjourStatistiquesJoueur(self):
        return self.AfficherStatistiquesJoueurs()


teama = Equipe()
print(teama.ajouterJoueur())
