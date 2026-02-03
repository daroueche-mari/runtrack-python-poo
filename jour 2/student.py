class Student:
    def __init__(self):
        self._nom_ = ""
        self._prenom_ = ""
        self._numero_etudiant = 0
        self._credit_ = 0
        self._level_ = self._studentEval_()

    def add_credits(self):
        if self._credit_ == 0:
            self._credit_ = self._credit_ + 55
        return self._credit_

    def add_morecredits(self):
        if self._credit_ == 55:
            self._credit_ = self._credit_ + 20
        return self._credit_

    def add_morecreditsagain(self):
        if self._credit_ == 75:
            self._credit_ = self._credit_ + 20
        return self._credit_

    def changer_nom(self):
        if self._nom_ == "":
            self._nom_ = "Doe"
        return self._nom_

    def changer_prenom(self):
        if self._prenom_ == "":
            self._prenom_ = "John"
        return self._prenom_

    def changer_numero_etudiant(self):
        if self._numero_etudiant == 0:
            self._numero_etudiant = 145
        return self._numero_etudiant

    def _studentEval_(self):
        if self.totale() >= 90:
            return "Excellent"
        elif self.totale() >= 80:
            return "Très bien"
        elif self.totale() >= 80:
            return "Bien"
        elif self.totale() >= 80:
            return "Passable"
        elif self.totale() >= 80:
            return "Insuffisant"

    def studentInfo(self):
        add = self.changer_numero_etudiant()
        return (f"Prenom = {self.changer_prenom()}\n"
                f"Nom = {self.changer_nom()}\n"
                f"id = {add}\n"
                f"Niveau = {self._level_}")
        

    def afficher(self):
        return self.changer_prenom(), self.changer_nom(), self.changer_numero_etudiant()

    def totale(self):
        result = (
            self.add_credits() + self.add_morecredits() + self.add_morecreditsagain()
        )
        return result

    def verif_credits(self):
        while self.totale() > 0:
            return "c'est ok"
            break


studenta = Student()
print("Student :", studenta.afficher())

studentb = Student()
print("Le nombre de credit est :", studenta.totale(), studenta.verif_credits())

studentc = Student()
print("Note :", studentc._studentEval_())

studentd = Student()
print(studentd.studentInfo())
