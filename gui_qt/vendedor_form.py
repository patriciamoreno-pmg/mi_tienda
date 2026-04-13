
# gui_qt/vendedor_form.py
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QTableWidget, 
                             QTableWidgetItem, QHeaderView, QMessageBox, QFrame, QComboBox)
from PyQt6.QtCore import Qt
from db.dao_vendedor import VendedorDAO
from db.dao_usuario import UsuarioDAO

class VendedorCRUD(QWidget):
    def __init__(self):
        super().__init__()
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
        
        title = QLabel("GESTIÓN DE VENDEDORES")
        title.setObjectName("HeaderTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        form_layout.addWidget(title)
        
        self.txt_nombre = QLineEdit(); self.txt_nombre.setPlaceholderText("Nombre")
        self.txt_apellido = QLineEdit(); self.txt_apellido.setPlaceholderText("Apellido")
        
        self.combo_usuario = QComboBox()
        self.cargar_usuarios()
        
        form_layout.addWidget(QLabel("Nombre:"))
        form_layout.addWidget(self.txt_nombre)
        form_layout.addWidget(QLabel("Apellido:"))
        form_layout.addWidget(self.txt_apellido)
        form_layout.addWidget(QLabel("Usuario asociado:"))
        form_layout.addWidget(self.combo_usuario)
        
        btn_add = QPushButton("👨‍💼 REGISTRAR VENDEDOR")
        btn_add.setObjectName("PrimaryBtn")
        btn_add.clicked.connect(self.add_vendedor)
        form_layout.addWidget(btn_add)
        
        form_layout.addStretch()
        
        # --- RIGHT: TABLE ---
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(4)
        self.tabla.setHorizontalHeaderLabels(["ID", "Nombre", "Apellido", "Usuario"])
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla.verticalHeader().setVisible(False)
        
        layout.addWidget(form_container)
        layout.addWidget(self.tabla)
        self.actualizar_tabla()

    def cargar_usuarios(self):
        usuarios = UsuarioDAO.listar()
        self.combo_usuario.clear()
        for u in usuarios:
            # u is (id, username, rol)
            self.combo_usuario.addItem(u[1], u[0])

    def actualizar_tabla(self):
        items = VendedorDAO.listar()
        self.tabla.setRowCount(0)
        for i, row in enumerate(items):
            self.tabla.insertRow(i)
            for j, val in enumerate(row):
                item = QTableWidgetItem(str(val))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.tabla.setItem(i, j, item)

    def add_vendedor(self):
        n = self.txt_nombre.text().strip()
        a = self.txt_apellido.text().strip()
        u_id = self.combo_usuario.currentData()
        
        if not n or not a or u_id is None: return
        
        if VendedorDAO.insertar(n, a, u_id):
            self.txt_nombre.clear(); self.txt_apellido.clear()
            self.actualizar_tabla()
        else:
            QMessageBox.critical(self, "Error", "No se pudo registrar.")
