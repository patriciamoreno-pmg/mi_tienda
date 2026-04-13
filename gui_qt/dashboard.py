
# gui_qt/dashboard.py
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QGridLayout
from PyQt6.QtCore import Qt

class ModernDashboard(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(30)
        
        header = QLabel("Dashboard de Control")
        header.setObjectName("HeaderTitle")
        layout.addWidget(header)
        
        # Grid for Stats Cards
        grid = QGridLayout()
        grid.setSpacing(20)
        
        # Example Stat Cards
        grid.addWidget(self.create_stat_card("Ventas Hoy", "$1,250.00", "#0984e3"), 0, 0)
        grid.addWidget(self.create_stat_card("Nuevos Clientes", "12", "#00b894"), 0, 1)
        grid.addWidget(self.create_stat_card("Stock Bajo", "5 Prod.", "#d63031"), 0, 2)
        grid.addWidget(self.create_stat_card("Facturas Pend.", "8", "#fdcb6e"), 0, 3)
        
        layout.addLayout(grid)
        
        # Welcome message or chart area
        welcome_card = QFrame()
        welcome_card.setObjectName("Card")
        welcome_layout = QVBoxLayout(welcome_card)
        welcome_layout.setContentsMargins(50, 50, 50, 50)
        
        msg = QLabel("¡Bienvenido al Sistema de Gestión de Mi Tienda!\n\nSeleccione una opción del menú lateral para comenzar a trabajar.")
        msg.setStyleSheet("font-size: 18px; color: #636e72;")
        msg.setAlignment(Qt.AlignmentFlag.AlignCenter)
        welcome_layout.addWidget(msg)
        
        layout.addWidget(welcome_card, 1)

    def create_stat_card(self, title, value, color):
        card = QFrame()
        card.setObjectName("Card")
        card.setMinimumHeight(150)
        card.setStyleSheet(f"QFrame {{ border-left: 5px solid {color}; }}")
        
        l = QVBoxLayout(card)
        t = QLabel(title)
        t.setStyleSheet("font-size: 14px; color: #636e72; font-weight: bold;")
        v = QLabel(value)
        v.setStyleSheet(f"font-size: 24px; color: {color}; font-weight: bold;")
        
        l.addWidget(t)
        l.addWidget(v)
        l.setAlignment(Qt.AlignmentFlag.AlignCenter)
        return card
