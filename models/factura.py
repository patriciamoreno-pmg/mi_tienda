# models/factura.py

class Factura:
    def __init__(self, id=None, cliente_id=None, vendedor_id=None, fecha=None, total=0.0):
        self.id = id
        self.cliente_id = cliente_id
        self.vendedor_id = vendedor_id
        self.fecha = fecha
        self.total = total
        self.items = []  # Lista de FacturaDetalle

    def agregar_item(self, detalle):
        self.items.append(detalle)

    def calcular_total(self):
        self.total = sum([d.cantidad * d.precio_unitario for d in self.items])
        return self.total


class FacturaDetalle:
    def __init__(self, factura_id=None, producto_id=None, cantidad=0, precio_unitario=0.0):
        self.factura_id = factura_id
        self.producto_id = producto_id
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario

    @property
    def subtotal(self):
        return self.cantidad * self.precio_unitario
