class Point :
    def __init__(self):
        self.x = 25
        self.y = 50

    def afficherLesPoints(self):
        return self.x, self.y  
     
    def afficherx(self):
        return self.x
    
    def affichery(self):
        return self.y
    
    def changerx(self):
        if self.x == 25:
            self.x = 29
            return self.x
        
    def changery(self):
        if self.y == 50:
            self.y = 55
            return self.y

data = Point()
print("Les coordonnées des points :", data.afficherLesPoints())
print("La coordonnée x est :", data.afficherx())
print("La coordonnée y est :", data.affichery())
print("La nouvelle coordonnée x est :", data.changerx())
print("La nouvelle coordonnée y est :", data.changery())