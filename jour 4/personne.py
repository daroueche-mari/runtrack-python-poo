class Personne:
    def __init__(self):
        self.age = 14

    def afficherAge(self):
        return self.age

    def bonjour(self):
        return "Hello"

    def modifierAge(self, valeur):
        self.age = valeur


humain = Personne()
humain.modifierAge(15)
print(humain.afficherAge())
# -----------------------------------------------


class Eleve(Personne):
    def __init__(self):
        super().__init__()

    def allerEnCours(self):
        return "Je vais en cours"

    def afficherAge(self):
        super().modifierAge(15)
        return "J'ai", self.age, "ans"


bot = Eleve()
print(bot.afficherAge())
print(bot.bonjour())
print(bot.allerEnCours())
# -----------------------------------------------

class Professeur(Personne):
    def __init__(self):
        super().__init__()
        self.__matiereEnseignee = "Français"

    def enseigner(self):
        super().modifierAge(40)
        super().bonjour()
        return self.age, self.bonjour() , "Le cours de", self.__matiereEnseignee, "va commencer"

entite = Professeur()
print(entite.enseigner())
