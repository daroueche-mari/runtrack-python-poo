class Cercle :
    def __init__(self):
        self.rayon = 2

    def changerRayon(self):
        if self.rayon == 2:
            self.rayon = 5
            return self.rayon
        
    def changerrayonAgain(self):
        if self.rayon == 2 or self.rayon == 5:
            self.rayon = 7
            return self.rayon
        
    def circonference(self):
        return 2 * 3.14 * self.rayon

    def aire(self): 
        return 3.14 * (self.rayon ** 2)

    def diametre(self):
        return self.aire() * 2
    
    def afficherinfos(self):
        return self.changerRayon(), self.circonference(), self.aire(), self.diametre() 
    
    def affichernewinfo(self):
        return self.changerrayonAgain(), self.circonference(), self.aire(), self.diametre()
    
    
cercleXray = Cercle()
print("cercleXray information :", cercleXray.afficherinfos())
cercleXblue = Cercle()
print("cercleXblue information :", cercleXblue.affichernewinfo())