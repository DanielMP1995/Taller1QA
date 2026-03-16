"""Decorator"""


class CafeBase:
    """Componente básico que será decorado"""

    def costo(self):
        return 2.0

    def descripcion(self):
        return "Café Solo"


class DecoradorCafe:
    """Base para los extras que se añadirán al café."""

    def __init__(self, cafe):
        self._cafe = cafe

    def costo(self):
        return self._cafe.costo()

    def descripcion(self):
        return self._cafe.descripcion()


class ConLeche(DecoradorCafe):
    """Decorador concreto que añade leche."""

    def costo(self):
        print("Añadiendo leche (+0.50)")
        return self._cafe.costo() + 0.5

    def descripcion(self):
        return self._cafe.descripcion() + ", Leche"



mi_cafe = CafeBase()
print(mi_cafe.descripcion())
print(mi_cafe.costo())
mi_cafe = ConLeche(mi_cafe)
print(f"Pedido: {mi_cafe.descripcion()} | Total: ${mi_cafe.costo()}")
