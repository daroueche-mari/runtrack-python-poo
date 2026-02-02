class Personne :
    def __init__(self):
        self.prenom = "John"
        self.nom = " Doe"
        self.secondprenom = "Jean"
        self.secondnom = " Dupond"

    def SePresenter(self):
        return self.prenom + self.nom
    
    def SePresenter2(self):
        return self.secondprenom + self.secondnom
    
humain = Personne()
print("Je suis", humain.SePresenter())        
print("Je suis", humain.SePresenter2()) 
