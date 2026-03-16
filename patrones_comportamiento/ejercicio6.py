""" Iterator """
from collections.abc import Iterable, Iterator


class Cancion:
    """Representa un elemento individual de la colección."""

    def __init__(self, nombre, artista):
        self.nombre = nombre
        self.artista = artista

    def __str__(self):
        return f"Reproduciendo: {self.nombre} - {self.artista}"


class PlaylistIterator(Iterator):
    """Encargado de llevar el control de la posición del recorrido."""

    def __init__(self, canciones):
        self._canciones = canciones
        self._posicion = 0

    def __next__(self):
        try:
            cancion = self._canciones[self._posicion]
            print(f" Accediendo al índice {self._posicion}")
            self._posicion += 1
            return cancion
        except IndexError:
            raise StopIteration


class Playlist(Iterable):
    """Colección que contiene las canciones y entrega un iterador."""

    def __init__(self):
        self._lista = []

    def agregar(self, cancion):
        self._lista.append(cancion)

    def __iter__(self):
        return PlaylistIterator(self._lista)


# Prueba
mi_musica = Playlist()
mi_musica.agregar(Cancion("Starboy", "The Weeknd"))
mi_musica.agregar(Cancion("Blue Jeans", "Lana del Rey"))

for cancion in mi_musica:
    print(cancion)
