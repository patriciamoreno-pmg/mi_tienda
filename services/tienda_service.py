# services/tienda_service.py

from db.dao_cliente import ClienteDAO
from db.dao_producto import ProductoDAO
from db.dao_vendedor import VendedorDAO
from db.dao_factura import FacturaDAO
from db.conexion import get_connection
from mysql.connector import Error


class TiendaService:

    # ================================================================
    #  CLIENTES
    # ================================================================
    @staticmethod
    def obtener_clientes():
        return ClienteDAO.listar()

    # ================================================================
    #  PRODUCTOS
    # ================================================================
    @staticmethod
    def obtener_productos():
        return ProductoDAO.listar()

    @staticmethod
    def verificar_stock(producto_id, cantidad):
        productos = ProductoDAO.listar()
        for p in productos:
            if p[0] == producto_id:
                return p[3] >= cantidad  # stock >= cantidad
        return False

    # ================================================================
    #  VENDEDORES
    # ================================================================
    @staticmethod
    def obtener_vendedores():
        return VendedorDAO.listar()

    # ================================================================
    #  FACTURACIÓN (transaccional)
    # ================================================================
    @staticmethod
    def crear_factura(cliente_id, vendedor_id, items):
        """
        items = [(producto_id, cantidad, precio_unitario), ...]
        """
        return FacturaDAO.crear_factura(cliente_id, vendedor_id, items)

    # ================================================================
    #  CONSULTA DE FACTURAS
    # ================================================================
    @staticmethod
    def obtener_facturas_resumen():
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT f.id, c.nombre, c.apellido, v.nombre, v.apellido, f.fecha, f.total
                FROM facturas f
                JOIN clientes c ON f.cliente_id = c.id
                JOIN vendedores v ON f.vendedor_id = v.id
                ORDER BY f.fecha DESC
            """)
            result = cursor.fetchall()
            return result
        except Error as e:
            print("Error al consultar facturas:", e)
            return []
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

