# models/usuario.py

class Usuario:
    def __init__(self, id=None, username="", password="", rol="cliente"):
        self.id = id
        self.username = username
        self.password = password    # HASH, no texto plano
        self.rol = rol

    def __str__(self):
        return f"{self.username} ({self.rol})"
