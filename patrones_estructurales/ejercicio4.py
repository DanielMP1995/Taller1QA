"""Proxy"""


class InternetReal:
    """El servicio real que queremos proteger."""

    def conectar(self, url):
        print(f"[Servidor] Accediendo de forma segura a: {url}")


class ProxyInternet:
    """Intermediario que filtra las conexiones prohibidas."""

    def __init__(self):
        self.servicio_real = InternetReal()
        self.sitios_bloqueados = ["facebook.com", "youtube.com"]

    def conectar(self, url):
        print(f"Verificando permisos para {url}...")
        if url in self.sitios_bloqueados:
            print(f"ACCESO DENEGADO a {url}")
        else:
            self.servicio_real.conectar(url)



red = ProxyInternet()
red.conectar("google.com")
red.conectar("facebook.com")
red.conectar("youtube.com")
