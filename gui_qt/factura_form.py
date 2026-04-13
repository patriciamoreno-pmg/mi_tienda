
# gui_qt/factura_form.py
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QTableWidget, 
                             QTableWidgetItem, QHeaderView, QMessageBox, 
                             QComboBox, QFrame)
from PyQt6.QtCore import Qt
from db.dao_cliente import ClienteDAO
from db.dao_producto import ProductoDAO
from db.dao_vendedor import VendedorDAO
from db.dao_factura import FacturaDAO

class FacturaCRUD(QWidget):
    def __init__(self):
        super().__init__()
        self.items = []
        self.productos_data = {}
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)
        
        # Header
        header = QLabel("GENERAR NUEVA FACTURA")
        header.setObjectName("HeaderTitle")
        layout.addWidget(header)
        
        # Config Card (Client & Seller)
        config_card = QFrame()
        config_card.setObjectName("Card")
        config_layout = QHBoxLayout(config_card)
        config_layout.setContentsMargins(20, 20, 20, 20)
        
        self.combo_cliente = QComboBox()
        self.combo_vendedor = QComboBox()
        
        config_layout.addWidget(QLabel("Cliente:"))
        config_layout.addWidget(self.combo_cliente, 2)
        config_layout.addSpacing(20)
        config_layout.addWidget(QLabel("Vendedor:"))
        config_layout.addWidget(self.combo_vendedor, 1)
        
        layout.addWidget(config_card)
        
        # Item Selector Card
        item_frame = QFrame()
        item_frame.setObjectName("Card")
        item_layout = QHBoxLayout(item_frame)
        item_layout.setContentsMargins(20, 20, 20, 20)
        
        self.combo_producto = QComboBox()
        self.txt_cantidad = QLineEdit()
        self.txt_cantidad.setPlaceholderText("Cant.")
        self.txt_cantidad.setFixedWidth(80)
        
        btn_add_item = QPushButton("➕ AÑADIR")
        btn_add_item.setObjectName("PrimaryBtn")
        btn_add_item.clicked.connect(self.add_item)
        
        item_layout.addWidget(QLabel("Producto:"))
        item_layout.addWidget(self.combo_producto, 3)
        item_layout.addWidget(self.txt_cantidad)
        item_layout.addWidget(btn_add_item)
        
        layout.addWidget(item_frame)
        
        # Details Table
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Producto", "Cant.", "P. Unit", "Subtotal"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.verticalHeader().setVisible(False)
        layout.addWidget(self.table)
        
        # Footer
        footer = QHBoxLayout()
        self.lbl_total = QLabel("Total: $0.00")
        self.lbl_total.setStyleSheet("font-size: 24px; font-weight: bold; color: #0984e3;")
        
        btn_save = QPushButton("💾 GUARDAR FACTURA")
        btn_save.setObjectName("PrimaryBtn")
        btn_save.setMinimumHeight(50)
        btn_save.clicked.connect(self.save_invoice)
        
        footer.addWidget(self.lbl_total)
        footer.addStretch()
        footer.addWidget(btn_save)
        
        layout.addLayout(footer)
        
        self.load_initial_data()

    def load_initial_data(self):
        # Clientes
        self.clientes_map = {}
        for c in ClienteDAO.listar():
            display = f"{c[0]} - {c[1]} {c[2]}"
            self.combo_cliente.addItem(display)
            self.clientes_map[display] = c[0]
            
        # Vendedores
        self.vendedores_map = {}
        for v in VendedorDAO.listar():
            display = f"{v[0]} - {v[1]} {v[2]}"
            self.combo_vendedor.addItem(display)
            self.vendedores_map[display] = v[0]
            
        # Productos
        self.productos_map = {}
        for p in ProductoDAO.listar():
            display = f"{p[0]} - {p[1]} (${p[2]})"
            self.combo_producto.addItem(display)
            self.productos_map[display] = p[0]
            self.productos_data[p[0]] = (p[1], p[2], p[3]) # nombre, precio, stock

    def add_item(self):
        prod_sel = self.combo_producto.currentText()
        cant_str = self.txt_cantidad.text().strip()
        
        if not prod_sel or not cant_str: return
        
        try:
            cantidad = int(cant_str)
            if cantidad <= 0: raise ValueError()
        except:
            QMessageBox.warning(self, "Error", "Cantidad inválida")
            return
            
        pid = self.productos_map[prod_sel]
        nombre, precio, stock = self.productos_data[pid]
        
        if cantidad > stock:
            QMessageBox.critical(self, "Stock", f"Stock insuficiente. Disponible: {stock}")
            return
            
        subtotal = cantidad * precio
        
        row = self.table.rowCount()
        self.table.insertRow(row)
        for j, val in enumerate([str(pid), nombre, str(cantidad), f"${precio:.2f}", f"${subtotal:.2f}"]):
            item = QTableWidgetItem(val)
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.table.setItem(row, j, item)
        
        self.items.append((pid, cantidad, precio))
        self.update_total()
        self.txt_cantidad.clear()

    def update_total(self):
        total = sum(i[1] * i[2] for i in self.items)
        self.lbl_total.setText(f"Total: ${total:,.2f}")

    def save_invoice(self):
        if not self.items:
            QMessageBox.warning(self, "Vacío", "Añada al menos un producto")
            return
            
        cid = self.clientes_map[self.combo_cliente.currentText()]
        vid = self.vendedores_map[self.combo_vendedor.currentText()]
        
        fid = FacturaDAO.crear_factura(cid, vid, self.items)
        if fid:
            QMessageBox.information(self, "Éxito", f"Factura #{fid} generada con éxito")
            self.items = []
            self.table.setRowCount(0)
            self.update_total()
        else:
            QMessageBox.critical(self, "Error", "No se pudo guardar la factura")
