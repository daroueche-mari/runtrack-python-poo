class Tache:
    def __init__(self):
        self.titre = ""
        self.message = ""
        self.statut = "à faire" or "terminer"

    # METHODES POUR LA TACHE SPORT
    def titresport(self):
        if self.titre == "":
            self.titre = "SPORT"
            return self.titre

    def messagesport(self):
        if self.message == "":
            self.message = "Course à pied dimanche"
            return self.message

    def etatsport(self):
        if self.titre == "SPORT" and self.message == "Course à pied dimanche":
            self.statut = "terminer"
            return self.statut

    # METHODE POUR LA TACHE CUISINE
    def titrecuisine(self):
        if self.titre == "":
            self.titre = "CUISINE"
            return self.titre

    def messagecuisine(self):
        if self.message == "":
            self.message = "Tester la recette de la tarte aux pommes"
            return self.message

    def etatcuisine(self):
        if (
            self.titre == "CUISINE"
            and self.message == "Tester la recette de la tarte aux pommes"
        ):
            self.statut = "à faire"
            return self.statut


one = Tache()
print("PLANNING DE DIMANCHE :")
print(one.titresport(), "\n", one.messagesport(), "\n", one.etatsport())
two = Tache()
print("PLANNING DE LUNDI :")
print(two.titrecuisine(), "\n", two.messagecuisine(), "\n", two.etatcuisine())


class ListedeTaches:
    def __init__(self):
        self.taches = []

    def ajouterTache(self):
        return self.taches.append(one)
    def supprimerTache(self):
        return self.taches.remove(one)
    def marquerCommeFinie(self):
        return "Fini"
    def afficherListe(self):
        return one, two
    def filterListe(self):
        if "Terminer" in one:
            return one
        elif "Terminer in two":
            return two
        
    def afficherone():
        return one
    def affichertwo():
        return two
    
o = ListedeTaches()
print(o.ajouterTache(one))
