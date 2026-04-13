from db.conexion import get_connection
from mysql.connector import Error

class FacturaDAO:

    @staticmethod
    def crear_factura(cliente_id, vendedor_id, items):
        """
        items = [(producto_id, cantidad, precio_unitario), ...]
        """
        conn = cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            conn.start_transaction()

            # Insertar factura
            cursor.execute(
                "INSERT INTO facturas (cliente_id, vendedor_id, fecha, total) VALUES (%s, %s, NOW(), 0)",
                (cliente_id, vendedor_id)
            )
            factura_id = cursor.lastrowid

            total = 0

            for producto_id, cantidad, precio in items:
                subtotal = cantidad * precio
                total += subtotal

                cursor.execute("""
                    INSERT INTO factura_detalle (factura_id, producto_id, cantidad, precio_unitario)
                    VALUES (%s, %s, %s, %s)
                """, (factura_id, producto_id, cantidad, precio))

                # Actualizar stock
                cursor.execute(
                    "UPDATE productos SET stock = stock - %s WHERE id = %s",
                    (cantidad, producto_id)
                )

            # Actualizar total
            cursor.execute(
                "UPDATE facturas SET total = %s WHERE id = %s",
                (total, factura_id)
            )

            conn.commit()
            return factura_id

        except Error as e:
            if conn:
                conn.rollback()
            print("Error al crear factura:", e)
            return None
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
