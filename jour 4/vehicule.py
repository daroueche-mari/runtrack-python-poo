class Vehicule:
    def __init__(self):
        self.marque = ""
        self.modele = ""
        self.annee = 0
        self.prix = 0

    def set_marque(self, marque):
        self.marque = marque

    def set_modele(self, modele):
        self.modele = modele

    def set_annee(self, annee):
        self.annee = annee

    def set_prix(self, prix):
        self.prix = prix

    def get_InformationsVehicule(self):
        return self.marque, self.modele, self.annee, self.prix
    
    def get_demarrer(self):
        return "Attention, je roule"


# carX = Vehicule()
# carX.marque()
# carX.modele()
# carX.annee()
# carX.prix()
# -----------------------------------------------


class Voiture(Vehicule):
    def __init__(self):
        super().__init__()
        self.portes = 4

    def get_InformationsVehicule(self):
        super().set_marque("Mercedes")
        super().set_modele("Classe A")
        super().set_annee(2020)
        super().set_prix(18500)
        return (
            self.marque,
            self.modele,
            self.annee,
            self.prix,
            self.portes,
            super().get_demarrer()
        )


carMercedes = Voiture()
print("Information du Vehicule")
print(*carMercedes.get_InformationsVehicule(), sep="\n")

# -----------------------------------------


class Moto(Vehicule):
    def __init__(self):
        super().__init__()
        self.roue = 2

    def get_InformationsVehicule(self):
        super().set_marque("Yamaha")
        super().set_modele("1200 Vmax")
        super().set_annee(1987)
        super().set_prix(4500)
        return (
            self.marque,
            self.modele,
            self.annee,
            self.prix,
            self.roue,
            super().get_demarrer()

        )


motoA = Moto()
print("Information du Vehicule")
print(*motoA.get_InformationsVehicule(), sep="\n")
