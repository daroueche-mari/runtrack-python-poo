class Operation :
    def __init__(self):
        self.nombre1 = 10
        self.nombre2 = 20
    
    def addition(self):
        return self.nombre1 + self.nombre2
    
result = Operation()
print(result)
print("Le nombre1 est", result.nombre1)
print("Le nombre2 est", result.nombre2)
print("Le résultat de l'addition est", result.addition())