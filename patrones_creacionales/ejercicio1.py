"""Builder"""


class Computadora:
    """Producto final que contiene múltiples componentes"""

    def __init__(self):
        self.cpu = None
        self.ram = None
        self.gpu = None

    def __str__(self):
        return f"Computadora [CPU: {self.cpu}, RAM: {self.ram}, GPU: {self.gpu}]"


class ComputadoraBuilder:
    """Clase encargada de la construcción paso a paso del producto"""

    def __init__(self):
        self.pc = Computadora()

    def añadir_cpu(self, modelo):
        print(f"Instalando procesador {modelo}")
        self.pc.cpu = modelo
        return self

    def añadir_ram(self, capacidad):
        print(f" Insertando memoria de {capacidad}")
        self.pc.ram = capacidad
        return self

    def añadir_gpu(self, modelo):
        print(f" Montando tarjeta gráfica {modelo}")
        self.pc.gpu = modelo
        return self

    def terminar(self):
        print(" Ensamblaje completado con éxito.")
        return self.pc



builder = ComputadoraBuilder()
mi_pc = (
    builder.añadir_cpu("Ryzen 9").añadir_ram("64GB").añadir_gpu("RTX 4090").terminar()
)
print(f"Resultado: {mi_pc}")
