class Commande:
    def __init__(self):
        self._numerodecommande_ = 104578
        self._listeplatcommander_ = []
        self._statutcommande_ = ""

    def ajoutplat(self):
        self._listeplatcommander_.append(
            ["Menu Tacos M 9,50$", "Boissons 1,00$", "Dessert 2,50$"]
        )
        return self._listeplatcommander_

    def numorder(self):
        num = self._numerodecommande_
        return num

    def calculprix(self):
        self.MenuTacosM = 9.50
        self.Boissons = 1.00
        self.Dessert = 2.50
        first = self.MenuTacosM + self.Boissons + self.Dessert
        result = first + self.ajoutertva()
        return result

    def ajoutertva(self):
        tva = 1 + 0.20
        return tva

    def etat(self):
        if self.calculprix() == 14.20:
            self._statutcommande_ = "En cours"
        return self._statutcommande_

    def show(self):
        if self.etat() == "En cours":
            return "Terminé"


order = Commande()
print("Commande :", order.numorder())
print(order.ajoutplat())
print("Totale à payer :", order.calculprix())
print("Statut de la commande :", order.etat())
print("Statut de la commande :",order.show())
