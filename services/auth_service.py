# services/auth_service.py
from db.dao_usuario import UsuarioDAO
import hashlib

class AuthService:

    @staticmethod
    def login(username, password):
        # Convertimos a hash para comparar
        password_hash = hashlib.sha256(password.encode()).hexdigest()

        usuario = UsuarioDAO.obtener_por_username(username)
        if usuario and usuario[2] == password_hash:
            return {
                "id": usuario[0],
                "username": usuario[1],
                "rol": usuario[3]
            }
        return None
