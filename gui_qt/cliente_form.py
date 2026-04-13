
# gui_qt/cliente_form.py
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QTableWidget, 
                             QTableWidgetItem, QHeaderView, QFormLayout, QMessageBox, QFrame)
from PyQt6.QtCore import Qt
from db.dao_cliente import ClienteDAO

class ClientCRUD(QWidget):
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
        
        self.lbl_titulo = QLabel("GESTIÓN DE CLIENTES")
        self.lbl_titulo.setObjectName("HeaderTitle")
        self.lbl_titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        form_layout.addWidget(self.lbl_titulo)
        
        self.txt_nombre = QLineEdit(); self.txt_nombre.setPlaceholderText("Nombre")
        self.txt_apellido = QLineEdit(); self.txt_apellido.setPlaceholderText("Apellido")
        self.txt_tel = QLineEdit(); self.txt_tel.setPlaceholderText("Teléfono")
        self.txt_correo = QLineEdit(); self.txt_correo.setPlaceholderText("Correo")
        
        form_layout.addWidget(QLabel("Nombre:"))
        form_layout.addWidget(self.txt_nombre)
        form_layout.addWidget(QLabel("Apellido:"))
        form_layout.addWidget(self.txt_apellido)
        form_layout.addWidget(QLabel("Teléfono:"))
        form_layout.addWidget(self.txt_tel)
        form_layout.addWidget(QLabel("Correo:"))
        form_layout.addWidget(self.txt_correo)
        
        self.btn_save = QPushButton("💾 GUARDAR CLIENTE")
        self.btn_save.setObjectName("PrimaryBtn")
        self.btn_save.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_save.clicked.connect(self.procesar_cliente)
        form_layout.addWidget(self.btn_save)
        
        btn_clear = QPushButton("🧹 LIMPIAR")
        btn_clear.setObjectName("SecondaryBtn")
        btn_clear.clicked.connect(self.limpiar_form)
        form_layout.addWidget(btn_clear)
        
        form_layout.addStretch()
        
        # --- RIGHT: TABLE ---
        table_container = QWidget()
        table_layout = QVBoxLayout(table_container)
        table_layout.setContentsMargins(0, 0, 0, 0)

        self.tabla = QTableWidget()
        self.tabla.setColumnCount(6)
        self.tabla.setHorizontalHeaderLabels(["ID", "Nombre", "Apellido", "Teléfono", "Correo", "Acciones"])
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla.verticalHeader().setVisible(False)
        self.tabla.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.tabla.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        
        table_layout.addWidget(self.tabla)
        
        layout.addWidget(form_container)
        layout.addWidget(table_container)
        self.actualizar_tabla()

    def actualizar_tabla(self):
        items = ClienteDAO.listar()
        self.tabla.setRowCount(0)
        for i, row in enumerate(items):
            self.tabla.insertRow(i)
            for j, val in enumerate(row):
                item = QTableWidgetItem(str(val))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.tabla.setItem(i, j, item)
            
            # Action Buttons
            btns_widget = QWidget()
            btns_layout = QHBoxLayout(btns_widget)
            btns_layout.setContentsMargins(2, 2, 2, 2)
            
            btn_edit = QPushButton("✏️")
            btn_edit.setToolTip("Editar")
            btn_edit.setFixedSize(30, 30)
            btn_edit.setStyleSheet("background-color: #0984e3; color: white; border-radius: 5px;")
            btn_edit.clicked.connect(lambda checked, r=row: self.cargar_para_editar(r))
            
            btn_del = QPushButton("🗑️")
            btn_del.setToolTip("Eliminar")
            btn_del.setFixedSize(30,30)
            btn_del.setStyleSheet("background-color: #d63031; color: white; border-radius: 5px;")
            btn_del.clicked.connect(lambda checked, id_c=row[0]: self.eliminar_cliente(id_c))
            
            btns_layout.addWidget(btn_edit)
            btns_layout.addWidget(btn_del)
            self.tabla.setCellWidget(i, 5, btns_widget)

    def cargar_para_editar(self, row):
        self.editando_id = row[0]
        self.txt_nombre.setText(row[1])
        self.txt_apellido.setText(row[2])
        self.txt_tel.setText(row[3])
        self.txt_correo.setText(row[4])
        self.lbl_titulo.setText("EDITAR CLIENTE")
        self.btn_save.setText("🔄 ACTUALIZAR CLIENTE")

    def eliminar_cliente(self, id_cliente):
        confirm = QMessageBox.question(self, "Confirmar", "¿Eliminar este cliente?",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if confirm == QMessageBox.StandardButton.Yes:
            if ClienteDAO.eliminar(id_cliente):
                self.actualizar_tabla()
            else:
                QMessageBox.critical(self, "Error", "No se pudo eliminar.")

    def procesar_cliente(self):
        n = self.txt_nombre.text().strip()
        a = self.txt_apellido.text().strip()
        t = self.txt_tel.text().strip()
        c = self.txt_correo.text().strip()
        
        if not all([n, a, t, c]):
            QMessageBox.warning(self, "Error", "Todos los campos son obligatorios.")
            return

        if self.editando_id:
            res = ClienteDAO.actualizar(self.editando_id, n, a, t, c)
        else:
            res = ClienteDAO.insertar(n, a, t, c)

        if res:
            self.limpiar_form()
            self.actualizar_tabla()
        else:
            QMessageBox.critical(self, "Error", "No se pudo guardar.")

    def limpiar_form(self):
        self.editando_id = None
        self.txt_nombre.clear(); self.txt_apellido.clear()
        self.txt_tel.clear(); self.txt_correo.clear()
        self.lbl_titulo.setText("GESTIÓN DE CLIENTES")
        self.btn_save.setText("💾 GUARDAR CLIENTE")
