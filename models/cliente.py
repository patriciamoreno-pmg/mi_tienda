# models/cliente.py

class Cliente:
    def __init__(self, id=None, nombre="", apellido="", telefono="", correo=""):
        self.id = id
        self.nombre = nombre
        self.apellido = apellido
        self.telefono = telefono
        self.correo = correo

    def __str__(self):
        return f"{self.nombre} {self.apellido} ({self.correo})"
