class Rectangle :
    def __init__(self):
        self.longueur = 0
        self.largeur = 0

    def choisir_longueur(self):
        if self.longueur == 0:
            self.longueur = float(input("Choisir la longueur du rectangle : "))
            return self.longueur

    def choisir_largeur(self):
        if self.largeur == 0:
            self.largeur = float(input("Choisir la largeur du rectangle : "))
            return self.largeur  
              
    def afficher_valeur(self):
       return self.choisir_longueur(), self.choisir_largeur()
    
rectanglea = Rectangle() 
print("Les dimensions du rectangle sont : ", rectanglea.afficher_valeur())       