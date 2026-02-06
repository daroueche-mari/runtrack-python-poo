class Rectangle:
    def __init__(self):
        self.__longueur = 0
        self.__largeur = 0
    
    def set_longueur(self, lon):
        self.__longueur = lon
        
    def set_largeur(self, lar):
        self.__largeur = lar

    def get_perimetre(self):
        return (self.__longueur + self.__largeur) * 2
    
    def get_surface(self):
        return self.__longueur * self.__largeur
    
    
        
figureA = Rectangle()
figureA.set_longueur(15)
figureA.set_largeur(10)
print(figureA.get_surface())
print(figureA.get_perimetre())

# ------------------------------------------------

class Parallelepipede(Rectangle):
    def __init__(self):
        super().__init__()
        self.hauteur = 5
    
    def get_volume(self):
        super().set_longueur(20)
        super().set_largeur(13)
        return self.get_surface() * self.hauteur 

figureB = Parallelepipede()
print(figureB.get_volume())
