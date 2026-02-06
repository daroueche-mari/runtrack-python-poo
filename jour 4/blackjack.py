class Carte:
    def __init__(self):
        self.valeur = 0
        self.couleur = ""
        self.cardFigure = 0
        self.card = 0
        self.cardAs = 0

    def set_card(self, card):
        combinaison = (2, 3, 4, 5, 6, 7, 8, 9, 10)
    
        if card in combinaison:
                    self.card = card
        elif card not in combinaison:
                    self.card = print("Erreur, la valeur d'une carte est entre 2 et 10 !")

    def set_figure(self, figure):
        point = 10
        if figure == point:     
            self.cardFigure = figure
        elif figure != point:
                    self.cardFigure = print("Erreur, une figure vaut 10 !")
                

    def get_card(self):
        return self.card

    def get_figure(self):
        return self.cardFigure


bot = Carte()
bot.set_card(1)
print(bot.get_card())
bot.set_figure(1)
print(bot.get_figure())


# ---------------------------------------------


class Jeu(Carte):
    def __init__(self):
        super().__init__()
        self.paquet = []
