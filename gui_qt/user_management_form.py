
# gui_qt/user_management_form.py
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QTableWidget, 
                             QTableWidgetItem, QHeaderView, QMessageBox, 
                             QComboBox, QInputDialog, QFrame)
from PyQt6.QtCore import Qt
from db.dao_usuario import UsuarioDAO

class UserCRUD(QWidget):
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
        
        title = QLabel("GESTIÓN DE USUARIOS")
        title.setObjectName("HeaderTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        form_layout.addWidget(title)
        
        self.txt_username = QLineEdit(); self.txt_username.setPlaceholderText("Username")
        self.combo_rol = QComboBox()
        self.combo_rol.addItems(["admin", "vendedor", "cliente"])
        
        form_layout.addWidget(QLabel("Nombre de Usuario:"))
        form_layout.addWidget(self.txt_username)
        form_layout.addWidget(QLabel("Rol de Acceso:"))
        form_layout.addWidget(self.combo_rol)
        
        btn_add = QPushButton("👤 CREAR USUARIO")
        btn_add.setObjectName("PrimaryBtn")
        btn_add.clicked.connect(self.add_user)
        form_layout.addWidget(btn_add)
        
        form_layout.addStretch()
        
        # --- RIGHT: TABLE ---
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Username", "Rol", "Acciones"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.verticalHeader().setVisible(False)
        
        layout.addWidget(form_container)
        layout.addWidget(self.table)
        self.actualizar_tabla()

    def actualizar_tabla(self):
        items = UsuarioDAO.listar()
        self.table.setRowCount(0)
        for i, row in enumerate(items):
            self.table.insertRow(i)
            # row is (id, username, rol)
            for j, val in enumerate(row):
                item = QTableWidgetItem(str(val))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(i, j, item)
            
            # Action Button
            btn_del = QPushButton("🗑️")
            btn_del.setFixedSize(30, 30)
            btn_del.setStyleSheet("background-color: #d63031; color: white; border-radius: 5px;")
            btn_del.clicked.connect(lambda checked, uid=row[0], u=row[1]: self.delete_user(uid, u))
            
            w = QWidget()
            l = QHBoxLayout(w)
            l.setContentsMargins(2, 2, 2, 2)
            l.setAlignment(Qt.AlignmentFlag.AlignCenter)
            l.addWidget(btn_del)
            self.table.setCellWidget(i, 3, w)

    def add_user(self):
        user = self.txt_username.text().strip()
        rol = self.combo_rol.currentText()
        if not user: return
        
        pwd, ok = QInputDialog.getText(self, "Seguridad", f"Asigne contraseña para {user}:", QLineEdit.EchoMode.Password)
        if ok and pwd:
            if UsuarioDAO.insertar(user, pwd, rol):
                self.txt_username.clear()
                self.actualizar_tabla()
            else:
                QMessageBox.critical(self, "Error", "No se pudo crear el usuario.")

    def delete_user(self, uid, user):
        if QMessageBox.question(self, "Confirmar", f"¿Eliminar a {user}?") == QMessageBox.StandardButton.Yes:
            if UsuarioDAO.eliminar(uid):
                self.actualizar_tabla()
