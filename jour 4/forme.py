class Forme:
    def __init__(self):
        pass

    def aire(self):
        return 0


# --------------------------------------------

class Rectangle(Forme):
    def __init__(self):
        super().__init__()
        self.largeur = 0
        self.hauteur = 0

    def set_largeur(self, lar):
        self.largeur = lar

    def set_longueur(self, lon):
        super().aire()
        self.hauteur = lon
        self.aire = self.hauteur

    def get_aire(self):
        return self.aire * self.largeur


figureA = Rectangle()
figureA.set_longueur(20)
figureA.set_largeur(10)
print(figureA.get_aire())

# ----------------------------------------------

class Cercle(Forme):
    def __init__(self):
        super().__init__()
        self.radius = 0
    
    def set_longueur(self, lon):
        if self.radius == 0:
            self.radius = lon

    def set_largeur(self, lar):
        super().aire()
        if self.radius == 25:
            self.radius = lar
            self.aire = self.radius

    def get_cerleaire(self):
        return self.aire * self.radius

figureB = Cercle()
figureB.set_longueur(25)
figureB.set_largeur(10)
print(figureB.get_cerleaire())

        