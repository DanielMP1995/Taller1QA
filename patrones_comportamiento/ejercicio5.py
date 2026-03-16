"""Mediatior"""


class ChatMediador:
    """Central de mensajes que coordina a los usuarios."""

    def enviar(self, mensaje, usuario_emisor):
        print(f"Distribuyendo mensaje de {usuario_emisor.nombre}")
        # Aquí se enviaría a todos los demás...


class Usuario:
    """Participante que solo habla con el mediador."""

    def __init__(self, nombre, mediador):
        self.nombre = nombre
        self.mediador = mediador

    def mandar_mensaje(self, msg):
        print(f"{self.nombre} dice: {msg}")
        self.mediador.enviar(msg, self)


sala = ChatMediador()
u1 = Usuario("Ana", sala)
u1.mandar_mensaje("Hola a todos")
u2 = Usuario("Luis", sala)
u2.mandar_mensaje("Estoy Feliz de unirme")
