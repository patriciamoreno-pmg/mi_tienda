from db.conexion import get_connection
from mysql.connector import Error

class VendedorDAO:

    @staticmethod
    def listar():
        conn = cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""SELECT v.id, v.nombre, v.apellido, u.username
                              FROM vendedores v
                              JOIN usuarios u ON v.usuario_id = u.id""")
            return cursor.fetchall()
        except Error as e:
            print("Error al listar vendedores:", e)
            return []
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def insertar(nombre, apellido, usuario_id):
        conn = cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            sql = """INSERT INTO vendedores (nombre, apellido, usuario_id)
                     VALUES (%s, %s, %s)"""
            cursor.execute(sql, (nombre, apellido, usuario_id))
            conn.commit()
            return cursor.lastrowid
        except Error as e:
            print("Error al insertar vendedor:", e)
            return None
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
    @staticmethod
    def actualizar(vendedor_id, nombre, apellido, usuario_id):
        conn = cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            sql = "UPDATE vendedores SET nombre=%s, apellido=%s, usuario_id=%s WHERE id=%s"
            cursor.execute(sql, (nombre, apellido, usuario_id, vendedor_id))
            conn.commit()
            return True
        except Error:
            return False
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def eliminar(vendedor_id):
        conn = cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM vendedores WHERE id = %s", (vendedor_id,))
            conn.commit()
            return True
        except Error:
            return False
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
