# db/dao_usuario.py
import hashlib
from db.conexion import get_connection
from mysql.connector import Error

class UsuarioDAO:

    @staticmethod
    def listar():
        conn = cursor = None
        try:
            conn = get_connection()
            if not conn: return []
            cursor = conn.cursor()
            cursor.execute("SELECT id, username, rol FROM usuarios ORDER BY id")
            return cursor.fetchall()  # [(id, username, rol), ...]
        except Error as e:
            print("Error listar usuarios:", e)
            return []
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def obtener_por_id(user_id):
        conn = cursor = None
        try:
            conn = get_connection()
            if not conn: return None
            cursor = conn.cursor()
            cursor.execute("SELECT id, username, password, rol FROM usuarios WHERE id = %s", (user_id,))
            return cursor.fetchone()
        except Error as e:
            print("Error obtener usuario por id:", e)
            return None
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def obtener_por_username(username):
        conn = cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT id, username, password, rol FROM usuarios WHERE username = %s", (username,))
            return cursor.fetchone()
        except Error as e:
            print("Error obtener usuario por username:", e)
            return None
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def insertar(username, password_plain, rol="cliente"):
        """
        Inserta un usuario. password_plain se convierte a SHA-256.
        Devuelve id insertado o None.
        """
        conn = cursor = None
        try:
            password_hash = hashlib.sha256(password_plain.encode()).hexdigest()
            conn = get_connection()
            if not conn: return None
            cursor = conn.cursor()
            cursor.execute("INSERT INTO usuarios (username, password, rol) VALUES (%s, %s, %s)",
                           (username, password_hash, rol))
            conn.commit()
            return cursor.lastrowid
        except Error as e:
            print("Error insertar usuario:", e)
            if conn:
                conn.rollback()
            return None
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def actualizar(user_id, username=None, password_plain=None, rol=None):
        """
        Actualiza campos provistos. Si password_plain es None no cambia la contraseña.
        Devuelve True/False.
        """
        conn = cursor = None
        try:
            sets = []
            params = []
            if username is not None:
                sets.append("username = %s")
                params.append(username)
            if password_plain is not None:
                password_hash = hashlib.sha256(password_plain.encode()).hexdigest()
                sets.append("password = %s")
                params.append(password_hash)
            if rol is not None:
                sets.append("rol = %s")
                params.append(rol)

            if not sets:
                return False  # nada que actualizar

            sql = "UPDATE usuarios SET " + ", ".join(sets) + " WHERE id = %s"
            params.append(user_id)

            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(sql, tuple(params))
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            print("Error actualizar usuario:", e)
            if conn:
                conn.rollback()
            return False
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def eliminar(user_id):
        conn = cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM usuarios WHERE id = %s", (user_id,))
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            print("Error eliminar usuario:", e)
            if conn:
                conn.rollback()
            return False
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

