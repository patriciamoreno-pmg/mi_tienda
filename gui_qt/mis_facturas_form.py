
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QLabel, QTableWidget, 
                             QTableWidgetItem, QHeaderView, QMessageBox)
from db.conexion import get_connection

class MyInvoices(QWidget):
    def __init__(self, usuario):
        super().__init__()
        self.usuario = usuario
        layout = QVBoxLayout(self)
        
        header = QLabel(f"Mis Facturas - {usuario['username']}")
        header.setObjectName("Header")
        layout.addWidget(header)
        
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Fecha", "Total", "Vendedor"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        layout.addWidget(self.table)
        
        self.load_data()

    def load_data(self):
        try:
            conn = get_connection()
            cur = conn.cursor()
            
            # Buscar cliente por username (usando el correo como aproximación según el diseño previo)
            cur.execute("SELECT id FROM clientes WHERE correo LIKE %s", (f"{self.usuario['username']}%",))
            res = cur.fetchone()
            if not res:
                QMessageBox.information(self, "Sin datos", "No hay cliente vinculado a este usuario")
                return
            
            cid = res[0]
            cur.execute("""
                SELECT f.id, f.fecha, f.total, CONCAT(v.nombre, ' ', v.apellido)
                FROM facturas f
                JOIN vendedores v ON f.vendedor_id = v.id
                WHERE f.cliente_id = %s ORDER BY f.fecha DESC
            """, (cid,))
            
            rows = cur.fetchall()
            self.table.setRowCount(len(rows))
            for i, row in enumerate(rows):
                for j, val in enumerate(row):
                    item = QTableWidgetItem(str(val))
                    if j == 2: item.setText(f"${float(val):,.2f}")
                    self.table.setItem(i, j, item)
            
            conn.close()
        except Exception as e:
            print(f"Error: {e}")
