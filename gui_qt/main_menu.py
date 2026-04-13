
# gui_qt/main_menu.py
from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QPushButton, QFrame, QStackedWidget, QMessageBox)
from PyQt6.QtCore import Qt
import traceback

class ModernMainMenu(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sistema de Gestión - Mi Tienda")
        self.resize(1280, 800)
        self.pages = {} # Lazy load pages
        self.init_ui()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # --- SIDEBAR ---
        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(260)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(10, 20, 10, 20)
        
        title = QLabel("MI TIENDA")
        title.setObjectName("SidebarTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sidebar_layout.addWidget(title)
        sidebar_layout.addSpacing(20)

        # Navigation Buttons
        self.nav_buttons = []
        self.menu_items = [
            ("📊 Dashboard", 0),
            ("👥 Clientes", 1),
            ("📦 Productos", 2),
            ("👨‍💼 Vendedores", 3),
            ("🧾 Facturas", 4),
            ("👤 Usuarios", 5)
        ]

        for text, index in self.menu_items:
            btn = QPushButton(text)
            btn.setObjectName("NavBtn")
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setCheckable(True)
            if index == 0: btn.setChecked(True)
            btn.clicked.connect(lambda checked, idx=index: self.switch_page(idx))
            sidebar_layout.addWidget(btn)
            self.nav_buttons.append(btn)

        sidebar_layout.addStretch()
        
        btn_logout = QPushButton("🚪 Cerrar Sesión")
        btn_logout.setObjectName("SecondaryBtn")
        btn_logout.clicked.connect(self.close)
        sidebar_layout.addWidget(btn_logout)

        # --- CONTENT AREA ---
        self.stack = QStackedWidget()
        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.stack)
        
        # Load first page (Dashboard)
        self.switch_page(0)

    def switch_page(self, index):
        if index not in self.pages:
            try:
                # Lazy import to avoid crashing at startup if one module is broken
                if index == 0:
                    from gui_qt.dashboard import ModernDashboard
                    widget = ModernDashboard()
                elif index == 1:
                    from gui_qt.cliente_form import ClientCRUD
                    widget = ClientCRUD()
                elif index == 2:
                    from gui_qt.producto_form import ProductCRUD
                    widget = ProductCRUD()
                elif index == 3:
                    from gui_qt.vendedor_form import VendedorCRUD
                    widget = VendedorCRUD()
                elif index == 4:
                    from gui_qt.factura_form import FacturaCRUD
                    widget = FacturaCRUD()
                elif index == 5:
                    from gui_qt.user_management_form import UserCRUD
                    widget = UserCRUD()
                
                self.pages[index] = widget
                self.stack.addWidget(widget)
            except Exception as e:
                error_trace = traceback.format_exc()
                print(f"Error cargando módulo {index}: {error_trace}")
                QMessageBox.critical(self, "Error de Módulo", 
                                   f"No se pudo cargar la página seleccionada.\n\n{error_trace}")
                return

        self.stack.setCurrentWidget(self.pages[index])
        
        # Manage button checked state
        for i, btn in enumerate(self.nav_buttons):
            btn.setChecked(i == index)
