
# gui_qt/producto_form.py
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QTableWidget, 
                             QTableWidgetItem, QHeaderView, QMessageBox, QFrame)
from PyQt6.QtCore import Qt
from db.dao_producto import ProductoDAO

class ProductCRUD(QWidget):
    def __init__(self):
        super().__init__()
        self.editando_id = None
        self.init_ui()

    def init_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(30)
        
        # --- LEFT: FORM ---
        form_container = QFrame()
        form_container.setObjectName("Card")
        form_container.setFixedWidth(350)
        form_layout = QVBoxLayout(form_container)
        form_layout.setContentsMargins(25, 30, 25, 30)
        form_layout.setSpacing(15)
        
        self.lbl_titulo = QLabel("GESTIÓN DE PRODUCTOS")
        self.lbl_titulo.setObjectName("HeaderTitle")
        self.lbl_titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        form_layout.addWidget(self.lbl_titulo)
        
        self.txt_nombre = QLineEdit(); self.txt_nombre.setPlaceholderText("Nombre del producto")
        self.txt_precio = QLineEdit(); self.txt_precio.setPlaceholderText("Precio (ej: 10.50)")
        self.txt_stock = QLineEdit(); self.txt_stock.setPlaceholderText("Stock inicial")
        
        form_layout.addWidget(QLabel("Nombre:"))
        form_layout.addWidget(self.txt_nombre)
        form_layout.addWidget(QLabel("Precio:"))
        form_layout.addWidget(self.txt_precio)
        form_layout.addWidget(QLabel("Stock:"))
        form_layout.addWidget(self.txt_stock)
        
        self.btn_save = QPushButton("📦 GUARDAR PRODUCTO")
        self.btn_save.setObjectName("PrimaryBtn")
        self.btn_save.clicked.connect(self.procesar_producto)
        form_layout.addWidget(self.btn_save)
        
        btn_clear = QPushButton("🧹 LIMPIAR")
        btn_clear.setObjectName("SecondaryBtn")
        btn_clear.clicked.connect(self.limpiar_form)
        form_layout.addWidget(btn_clear)
        
        form_layout.addStretch()
        
        # --- RIGHT: TABLE ---
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(5)
        self.tabla.setHorizontalHeaderLabels(["ID", "Nombre", "Precio", "Stock", "Acciones"])
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla.verticalHeader().setVisible(False)
        self.tabla.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        
        layout.addWidget(form_container)
        layout.addWidget(self.tabla)
        self.actualizar_tabla()

    def actualizar_tabla(self):
        items = ProductoDAO.listar()
        self.tabla.setRowCount(0)
        for i, row in enumerate(items):
            self.tabla.insertRow(i)
            # Row is (id, nombre, precio, stock)
            for j, val in enumerate(row):
                item = QTableWidgetItem(str(val))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.tabla.setItem(i, j, item)
            
            # Action Buttons
            btns_widget = QWidget()
            btns_layout = QHBoxLayout(btns_widget)
            btns_layout.setContentsMargins(2, 2, 2, 2)
            
            btn_edit = QPushButton("✏️")
            btn_edit.setFixedSize(30, 30)
            btn_edit.setStyleSheet("background-color: #0984e3; color: white; border-radius: 5px;")
            btn_edit.clicked.connect(lambda checked, r=row: self.cargar_para_editar(r))
            
            btn_del = QPushButton("🗑️")
            btn_del.setFixedSize(30,30)
            btn_del.setStyleSheet("background-color: #d63031; color: white; border-radius: 5px;")
            btn_del.clicked.connect(lambda checked, id_p=row[0]: self.eliminar_producto(id_p))
            
            btns_layout.addWidget(btn_edit)
            btns_layout.addWidget(btn_del)
            self.tabla.setCellWidget(i, 4, btns_widget)

    def cargar_para_editar(self, row):
        self.editando_id = row[0]
        self.txt_nombre.setText(row[1])
        self.txt_precio.setText(str(row[2]))
        self.txt_stock.setText(str(row[3]))
        self.lbl_titulo.setText("EDITAR PRODUCTO")
        self.btn_save.setText("🔄 ACTUALIZAR PRODUCTO")

    def eliminar_producto(self, id_p):
        if QMessageBox.question(self, "Confirmar", "¿Eliminar producto?") == QMessageBox.StandardButton.Yes:
            if ProductoDAO.eliminar(id_p):
                self.actualizar_tabla()

    def procesar_producto(self):
        n = self.txt_nombre.text().strip()
        p = self.txt_precio.text().strip()
        s = self.txt_stock.text().strip()
        
        if not n or not p or not s: return

        if self.editando_id:
            res = ProductoDAO.actualizar(self.editando_id, n, float(p), int(s))
        else:
            res = ProductoDAO.insertar(n, float(p), int(s))

        if res:
            self.limpiar_form()
            self.actualizar_tabla()

    def limpiar_form(self):
        self.editando_id = None
        self.txt_nombre.clear(); self.txt_precio.clear(); self.txt_stock.clear()
        self.lbl_titulo.setText("GESTIÓN DE PRODUCTOS")
        self.btn_save.setText("📦 GUARDAR PRODUCTO")
