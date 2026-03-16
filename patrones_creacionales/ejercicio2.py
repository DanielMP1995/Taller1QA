"""Prototype"""

import copy


class Monstruo:
    """Clase que permite clonarse a sí misma mediante una copia profunda"""

    def __init__(self, tipo, vida):
        self.tipo = tipo
        self.vida = vida

    def clonar(self):
        print(f"Clonando criatura de tipo: {self.tipo}")
        return copy.deepcopy(self)

    def __str__(self):
        return f"Monstruo: {self.tipo} | Vida: {self.vida}"



prototipo_zombie = Monstruo("Zombie", 100)
zombie_1 = prototipo_zombie.clonar()
zombie_2 = prototipo_zombie.clonar()
zombie_2.vida = 150

print(zombie_1)
print(zombie_2)
