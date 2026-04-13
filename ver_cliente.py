# e:\MaterialApoyo\Python\mi_tienda_Tkinter\ver_cliente.py
import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QLineEdit, QPushButton, 
                             QTableWidget, QTableWidgetItem, QHeaderView)
from PyQt6.QtCore import Qt
from db.dao_cliente import ClienteDAO

STYLE = """
QMainWindow { background-color: #0f172a; }
QWidget { font-family: 'Segoe UI'; color: #f8fafc; }
QFrame#Card { background-color: #1e293b; border-radius: 12px; border: 1px solid #334155; }
QLineEdit { padding: 10px; background-color: #0f172a; border: 1px solid #334155; border-radius: 6px; color: white; }
QPushButton { padding: 10px; background-color: #3b82f6; color: white; border-radius: 6px; font-weight: bold; }
QTableWidget { background-color: #1e293b; color: white; border: none; }
"""

class VistaCliente(QWidget):
    def __init__(self):
        super().__init__()
        layout = QHBoxLayout(self)
        
        # Formulario Lateral
        form_panel = QWidget()
        form_panel.setFixedWidth(300)
        form_layout = QVBoxLayout(form_panel)
        
        title = QLabel("NUEVO CLIENTE")
        title.setStyleSheet("font-size: 20px; font-weight: bold; color: #3b82f6;")
        form_layout.addWidget(title)
        
        self.txt_n = QLineEdit(); self.txt_n.setPlaceholderText("Nombre")
        self.txt_a = QLineEdit(); self.txt_a.setPlaceholderText("Apellido")
        self.txt_t = QLineEdit(); self.txt_t.setPlaceholderText("Teléfono")
        self.txt_c = QLineEdit(); self.txt_c.setPlaceholderText("Correo")
        
        form_layout.addWidget(self.txt_n); form_layout.addWidget(self.txt_a)
        form_layout.addWidget(self.txt_t); form_layout.addWidget(self.txt_c)
        
        btn = QPushButton("💾 GUARDAR CLIENTE")
        form_layout.addWidget(btn)
        form_layout.addStretch()
        
        # Tabla
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(5)
        self.tabla.setHorizontalHeaderLabels(["ID", "Nombre", "Apellido", "Teléfono", "Correo"])
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        
        layout.addWidget(form_panel)
        layout.addWidget(self.tabla)
        self.cargar()

    def cargar(self):
        datos = ClienteDAO.listar()
        self.tabla.setRowCount(0)
        for i, r in enumerate(datos):
            self.tabla.insertRow(i)
            for j, v in enumerate(r):
                self.tabla.setItem(i, j, QTableWidgetItem(str(v)))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLE)
    win = QMainWindow()
    win.setWindowTitle("Tienda Pro - Clientes")
    win.setCentralWidget(VistaCliente())
    win.resize(1100, 600)
    win.show()
    sys.exit(app.exec())
