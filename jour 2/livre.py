class Livre:
    def __init__(self):
        self.auteur = "Guillaume Art"
        self.titre = "Le Fleuve Rouge"
        self.nombres_de_pages = 300
        self._disponible_ = True

    def verification(self):
        if self._disponible_:
            return True  
        elif self._disponible_ == False:
            return False

    def emprunter(self):
        if self.verification() == True:
            print("Le livre a été emprunté.")
            self._disponible_ = False

    def rendre(self):
        if self.emprunter() == print("Le livre a été emprunté."):
            print("Le livre a été rendu.")
            self._disponible_ = True
            
    def afficher_rendu(self):
        return self.verification(), self.emprunter(), self.rendre()

    def changer_auteur(self):
        if self.auteur == "Guillaume Art":
            self.auteur = input("Changer l'auteur du livre : ")
            return self.auteur

    def changer_titre(self):
        if self.titre == "Le Fleuve Rouge":
            self.titre = input("Changer le titre du livre : ")
            return self.titre

    def changer_nombres_de_pages(self):    
        if self.nombres_de_pages > 0:
            self.nombres_de_pages = float(input("Changer le nombre de pages du livre : "))
        else:
            print("Le nombre de pages n'est pas un nombre entier positif.")

        return self.nombres_de_pages
    
    def afficher_informations(self):
        return self.changer_auteur(), self.changer_titre(), self.changer_nombres_de_pages() 
    
    def affiche_valeur_actuelle(self):
        return self.auteur, self.titre, self.nombres_de_pages
  
livrea = Livre()       
print("Les informations du livre sont : ", livrea.afficher_informations()) 
print("---------------------------------------------------")
livreb = Livre()       
print("Informations actuelle : ", livreb.affiche_valeur_actuelle())   
print("---------------------------------------------------")
livrec = Livre()       
print("L'état du livre est : ", livrec.afficher_rendu())