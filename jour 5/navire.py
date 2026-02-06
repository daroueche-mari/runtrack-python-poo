class Part:
    def __init__(self, name, material):
        self.name = name
        self.material = material

    def change_material(self, new_material):
        self.material = new_material

    def __str__(self):
        return f"Pièce : {self.name} | Matériau : {self.material}"


class Ship:
    def __init__(self, name):
        self.name = name
        # Dictionnaire privé d'objets Part
        self.__parts = {
            "mât": Part("Mât", "Bois"),
            "coque": Part("Coque", "Acier"),
            "voile": Part("Voile", "Lin")
        }
        self.history = []

    def display_state(self):
        print(f"\nÉtat du navire '{self.name}':")
        for part in self.__parts.values():
            print(f"  - {part}")

    def replace_part(self, part_name, new_part):
        clean_name = part_name.lower()
        if clean_name in self.__parts:
            old_part = self.__parts[clean_name]
            self.__parts[clean_name] = new_part
            self.history.append(f"Remplacement de {old_part.name} par {new_part.name}")
        else:
            print("Pièce introuvable.")

    # 3a. Passage par référence
    def change_part_material(self, part_name, new_material):
        clean_name = part_name.lower()
        if clean_name in self.__parts:
            # On modifie l'objet directement en mémoire
            self.__parts[clean_name].change_material(new_material)
            self.history.append(f"Modification de {clean_name} : nouveau matériau {new_material}")
    

class RacingShip(Ship):
    def __init__(self, name, max_speed):
        super().__init__(name)
        self.max_speed = max_speed

    def display_speed(self):
        print(f"Vitesse maximale : {self.max_speed} nœuds")



def menu():
    mon_bateau = RacingShip("Black Pearl", 45)
    
    while True:
        print("\n--- MENU NAVIRE ---")
        print("1. Afficher l'état")
        print("2. Modifier le matériau d'une pièce (Référence)")
        print("3. Remplacer une pièce")
        print("4. Afficher l'historique")
        print("5. Quitter")
        
        choix = input("Votre choix : ")

        if choix == "1":
            mon_bateau.display_state()
            mon_bateau.display_speed()
        
        elif choix == "2":
            nom = input("Nom de la pièce (mât, coque, voile) : ")
            mat = input("Nouveau matériau : ")
            mon_bateau.change_part_material(nom, mat)
            print("Modification effectuée.")

        elif choix == "3":
            nom_existant = input("Pièce à remplacer : ")
            nom_nouveau = input("Nom de la nouvelle pièce : ")
            mat_nouveau = input("Matériau de la nouvelle pièce : ")
            nouvelle_p = Part(nom_nouveau, mat_nouveau)
            mon_bateau.replace_part(nom_existant, nouvelle_p)

        elif choix == "4":
            print("\nHistorique des modifications :")
            for h in mon_bateau.history:
                print(f"- {h}")

        elif choix == "5":
            break
menu()