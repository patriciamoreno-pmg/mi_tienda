
# gui_qt/login_form.py
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QLabel, QLineEdit, 
                             QPushButton, QFrame, QMessageBox)
from PyQt6.QtCore import Qt, pyqtSignal
from services.auth_service import AuthService

class ModernLogin(QWidget):
    login_success = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Main Card
        card = QFrame()
        card.setObjectName("Card")
        card.setFixedSize(400, 500)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(40, 40, 40, 40)
        card_layout.setSpacing(20)
        
        # Header
        title = QLabel("Bienvenido")
        title.setObjectName("HeaderTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(title)
        
        # Inputs
        self.user_input = QLineEdit()
        self.user_input.setPlaceholderText("Usuario")
        self.user_input.setFixedHeight(45)
        
        self.pass_input = QLineEdit()
        self.pass_input.setPlaceholderText("Contraseña")
        self.pass_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.pass_input.setFixedHeight(45)
        
        card_layout.addWidget(self.user_input)
        card_layout.addWidget(self.pass_input)
        
        # Login Button
        self.btn_login = QPushButton("Iniciar Sesión")
        self.btn_login.setObjectName("PrimaryBtn")
        self.btn_login.setFixedHeight(50)
        self.btn_login.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_login.clicked.connect(self.handle_login)
        card_layout.addWidget(self.btn_login)
        
        card_layout.addStretch()
        layout.addWidget(card)

    def handle_login(self):
        username = self.user_input.text().strip()
        password = self.pass_input.text().strip()
        
        if not username or not password:
            QMessageBox.warning(self, "Error", "Por favor ingrese usuario y contraseña.")
            return

        user = AuthService.login(username, password)
        if user:
            self.login_success.emit()
        else:
            QMessageBox.critical(self, "Error", "Usuario o contraseña incorrectos.")
