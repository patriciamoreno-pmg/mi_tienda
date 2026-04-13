from db.conexion import get_connection
from mysql.connector import Error

class ClienteDAO:

    @staticmethod
    def listar():
        conn = None
        cursor = None
        try:
            conn = get_connection()
            if not conn: return []
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM clientes")
            return cursor.fetchall()
        except Error as e:
            print("Error al listar clientes:", e)
            return []
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def insertar(nombre, apellido, telefono, correo):
        conn = None
        cursor = None
        try:
            conn = get_connection()
            if not conn: return None
            cursor = conn.cursor()
            sql = """INSERT INTO clientes (nombre, apellido, telefono, correo)
                     VALUES (%s, %s, %s, %s)"""
            cursor.execute(sql, (nombre, apellido, telefono, correo))
            conn.commit()
            return cursor.lastrowid
        except Error as e:
            print("Error al insertar cliente:", e)
            return None
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def eliminar(cliente_id):
        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM clientes WHERE id = %s", (cliente_id,))
            conn.commit()
            return cursor.rowcount
        except Error as e:
            print("Error al eliminar cliente:", e)
            return 0
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
    @staticmethod
    def eliminar(cliente_id):
        conn = cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM clientes WHERE id = %s", (cliente_id,))
            conn.commit()
            return True
        except Error:
            return False
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def actualizar(cliente_id, nombre, apellido, telefono, correo):
        conn = cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            sql = "UPDATE clientes SET nombre=%s, apellido=%s, telefono=%s, correo=%s WHERE id=%s"
            cursor.execute(sql, (nombre, apellido, telefono, correo, cliente_id))
            conn.commit()
            return True
        except Error:
            return False
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
