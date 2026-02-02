class Produit :
        nom = "XA-20"
        prixHT = 100.0
        TVA = 0.20 

        def CalculerPrixTTC(self):
            return self.prixHT * (1 + self.TVA)

        def afficher(self):
              return self.nom, self.prixHT, self.TVA, self.CalculerPrixTTC()

        def changernom(self):
              if self.nom == "XA-20":
                    self.nom = "ZX-21"
                    return self.nom
                   
        def changerprix(self):
            if self.prixHT == 100.0:
                  self.prixHT = 150.0
                  return self.prixHT
              
        def affichernew(self):
              return self.changernom(), self.changerprix()
        
        def changernomAgain(self):
              if self.nom == "ZX-21":
                    self.nom = "AB-30"
                    return self.nom
        def changerprixAgain(self):
            if self.prixHT == 150.0:
                  self.prixHT = 200.0
                  return self.prixHT

        def affichernewAgain(self):
              return self.changernomAgain(), self.changerprixAgain()
        
articleA = Produit()
print("Article A information :", articleA.afficher())
articleB = Produit()
print("Article B information :", articleB.affichernew())
articleC = Produit()
print("Article C information :", articleB.affichernewAgain())