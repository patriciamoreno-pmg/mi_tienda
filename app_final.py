
import sys
import mysql.connector
from configparser import ConfigParser
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QLineEdit, QPushButton, 
                             QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox, QFrame, QStackedWidget)
from PyQt6.QtCore import Qt

# --- UTILS: DATABASE ---
def get_db_connection():
    try:
        config = ConfigParser()
        config.read('config/config.ini')
        return mysql.connector.connect(
            host=config.get('mysql', 'host'),
            user=config.get('mysql', 'user'),
            password=config.get('mysql', 'password'),
            database=config.get('mysql', 'database'),
            port=config.getint('mysql', 'port')
        )
    except Exception as e:
        print(f"Error DB: {e}")
        return None

# --- GLOBAL STYLES (Teal & Dark Admin) ---
STYLE_SHEET = """
QMainWindow { background-color: #f7f9fb; }
QWidget { font-family: 'Segoe UI', Arial; font-size: 14px; }

/* Sidebar */
QFrame#Sidebar {
    background-color: #2c3e50;
    border: none;
}
QLabel#SidebarTitle {
    color: white;
    font-size: 28px;
    font-weight: bold;
    padding: 20px;
    margin-bottom: 10px;
}

/* Sidebar Buttons (Pill Style) */
QPushButton#NavBtn {
    background-color: #1abc9c;
    color: white;
    border-radius: 20px;
    padding: 12px;
    font-weight: bold;
    margin: 5px 15px;
    border: none;
    text-align: center;
}
QPushButton#NavBtn:hover {
    background-color: #16a085;
}
QPushButton#NavBtn:checked {
    background-color: #16a085;
    border: 2px solid white;
}

/* Content Area */
QLabel#PageHeader {
    color: #1abc9c;
    font-size: 32px;
    font-weight: bold;
    margin-bottom: 20px;
    letter-spacing: 2px;
}

/* Forms Card */
QFrame#FormCard {
    background-color: white;
    border-radius: 15px;
    border: 1px solid #dfe6e9;
}

QLineEdit {
    padding: 10px;
    border: 1px solid #dfe6e9;
    border-radius: 8px;
    background-color: #fdfdfd;
}
QLineEdit:focus {
    border: 2px solid #1abc9c;
}

/* Table Style */
QTableWidget {
    background-color: white;
    border: 1px solid #dfe6e9;
    gridline-color: #f1f2f6;
    border-radius: 10px;
}
QHeaderView::section {
    background-color: #1abc9c;
    color: white;
    padding: 12px;
    font-weight: bold;
    border: 1px solid #16a085;
}

QPushButton#ActionBtn {
    background-color: #2c3e50;
    color: white;
    border-radius: 8px;
    padding: 10px 20px;
    font-weight: bold;
}
"""

# --- BASE MODULE CLASS ---
class BaseModule(QWidget):
    def __init__(self, title):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(40, 30, 40, 30)
        
        self.header = QLabel(title)
        self.header.setObjectName("PageHeader")
        self.header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.layout.addWidget(self.header)
        
        # Search & Actions Bar
        self.top_bar = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(f"Buscar {title.lower()}...")
        self.search_input.setFixedWidth(300)
        self.top_bar.addWidget(self.search_input)
        self.top_bar.addStretch()
        
        self.layout.addLayout(self.top_bar)
        
        # Table
        self.table = QTableWidget()
        self.table.verticalHeader().setVisible(False)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.layout.addWidget(self.table)
        
        # Control Buttons
        self.bottom_bar = QHBoxLayout()
        self.bottom_bar.addStretch()
        self.btn_ref = QPushButton("🔄 Actualizar")
        self.btn_ref.setObjectName("ActionBtn")
        self.bottom_bar.addWidget(self.btn_ref)
        self.layout.addLayout(self.bottom_bar)

# --- MODULES ---
class ClientesModule(BaseModule):
    def __init__(self):
        super().__init__("CLIENTES")
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Nombre", "Apellido", "Teléfono", "Correo"])
        self.btn_ref.clicked.connect(self.load_data)
        self.load_data()

    def load_data(self):
        conn = get_db_connection()
        if not conn: return
        cursor = conn.cursor()
        cursor.execute("SELECT id, nombre, apellido, telefono, correo FROM clientes")
        rows = cursor.fetchall()
        self.table.setRowCount(0)
        for i, row in enumerate(rows):
            self.table.insertRow(i)
            for j, val in enumerate(row):
                item = QTableWidgetItem(str(val))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(i, j, item)
        conn.close()

class ProductosModule(BaseModule):
    def __init__(self):
        super().__init__("PRODUCTOS")
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Nombre", "Precio", "Stock"])
        self.btn_ref.clicked.connect(self.load_data)
        self.load_data()

    def load_data(self):
        conn = get_db_connection()
        if not conn: return
        cursor = conn.cursor()
        cursor.execute("SELECT id, nombre, precio, stock FROM productos")
        rows = cursor.fetchall()
        self.table.setRowCount(0)
        for i, row in enumerate(rows):
            self.tabla_item(i, row)
        conn.close()

    def tabla_item(self, i, row):
        self.table.insertRow(i)
        for j, val in enumerate(row):
            item = QTableWidgetItem(str(val))
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.table.setItem(i, j, item)

class VentasModule(BaseModule):
    def __init__(self):
        super().__init__("VENTAS / FACTURAS")
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Fecha", "Cliente", "Total", "Vendedor"])
        self.btn_ref.clicked.connect(self.load_data)
        self.load_data()

    def load_data(self):
        conn = get_db_connection()
        if not conn: return
        cursor = conn.cursor()
        cursor.execute("SELECT f.id, f.fecha, c.nombre, f.total, v.nombre FROM facturas f JOIN clientes c ON f.cliente_id = c.id JOIN vendedores v ON f.vendedor_id = v.id")
        rows = cursor.fetchall()
        self.table.setRowCount(0)
        for i, row in enumerate(rows):
            self.table.insertRow(i)
            for j, val in enumerate(row):
                item = QTableWidgetItem(str(val))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(i, j, item)
        conn.close()

# --- MAIN CONTROLLER ---
class AppPro(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sistema de Gestión Comercial v3.0")
        self.resize(1300, 850)
        
        central = QWidget()
        self.setCentralWidget(central)
        layout = QHBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Sidebar
        self.sidebar = QFrame()
        self.sidebar.setObjectName("Sidebar")
        self.sidebar.setFixedWidth(280)
        sidebar_layout = QVBoxLayout(self.sidebar)
        
        title = QLabel("SISTEMA")
        title.setObjectName("SidebarTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sidebar_layout.addWidget(title)
        
        # Menu Buttons
        self.btn_clientes = self.create_nav_btn("👥 Clientes", 0)
        self.btn_productos = self.create_nav_btn("📦 Productos", 1)
        self.btn_ventas = self.create_nav_btn("💰 Facturas", 2)
        self.btn_dash = self.create_nav_btn("📊 Dashboard", 3)
        
        sidebar_layout.addWidget(self.btn_clientes)
        sidebar_layout.addWidget(self.btn_productos)
        sidebar_layout.addWidget(self.btn_ventas)
        sidebar_layout.addWidget(self.btn_dash)
        
        sidebar_layout.addStretch()
        
        logout = QPushButton("🚪 Cerrar Sesión")
        logout.setObjectName("NavBtn")
        logout.setStyleSheet("background-color: #e74c3c;")
        sidebar_layout.addWidget(logout)
        
        # Stacked Screens
        self.stack = QStackedWidget()
        self.mod_clientes = ClientesModule()
        self.mod_productos = ProductosModule()
        self.mod_ventas = VentasModule()
        
        self.stack.addWidget(self.mod_clientes)
        self.stack.addWidget(self.mod_productos)
        self.stack.addWidget(self.mod_ventas)
        self.stack.addWidget(QWidget()) # Placeholder dash
        
        layout.addWidget(self.sidebar)
        layout.addWidget(self.stack)

    def create_nav_btn(self, text, index):
        btn = QPushButton(text)
        btn.setObjectName("NavBtn")
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.clicked.connect(lambda: self.stack.setCurrentIndex(index))
        return btn

# --- RUN ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLE_SHEET)
    main = AppPro()
    main.show()
    sys.exit(app.exec())
