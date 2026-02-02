class Animal:
    def __init__(self):
        self.age = 0
        self.prenom = ""

    def vieillir(self):
        self.age += 1
        return self.age
    def nommer(speed):
        speed = "speed"
        return speed


info = Animal()
print("L'âge de l'animal :", info.age)
print("L'age de l'animal :", info.vieillir())
print("L'animal se nomme :", info.nommer())