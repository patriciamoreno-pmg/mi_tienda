from db.conexion import get_connection
from mysql.connector import Error

class ProductoDAO:

    @staticmethod
    def listar():
        conn = cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM productos")
            return cursor.fetchall()
        except Error as e:
            print("Error al listar productos:", e)
            return []
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def insertar(nombre, precio, stock):
        conn = cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            sql = "INSERT INTO productos (nombre, precio, stock) VALUES (%s, %s, %s)"
            cursor.execute(sql, (nombre, precio, stock))
            conn.commit()
            return cursor.lastrowid
        except Error as e:
            print("Error al insertar producto:", e)
            return None
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def actualizar_stock(producto_id, cantidad):
        conn = cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            sql = "UPDATE productos SET stock = stock - %s WHERE id = %s"
            cursor.execute(sql, (cantidad, producto_id))
            conn.commit()
        except Error as e:
            print("Error al actualizar stock:", e)
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
    @staticmethod
    def actualizar(producto_id, nombre, precio, stock):
        conn = cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            sql = "UPDATE productos SET nombre=%s, precio=%s, stock=%s WHERE id=%s"
            cursor.execute(sql, (nombre, precio, stock, producto_id))
            conn.commit()
            return True
        except Error:
            return False
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def eliminar(producto_id):
        conn = cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM productos WHERE id = %s", (producto_id,))
            conn.commit()
            return True
        except Error:
            return False
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
