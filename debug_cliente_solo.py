# e:\MaterialApoyo\Python\mi_tienda_Tkinter\debug_cliente_solo.py
import sys
import mysql.connector
from configparser import ConfigParser
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QLineEdit, QPushButton, 
                             QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox)
from PyQt6.QtCore import Qt

# Estilo integrado para no depender de otros archivos
STYLE = """
QMainWindow { background-color: #f0f2f5; }
QWidget { font-family: 'Segoe UI', Arial; font-size: 14px; color: #2d3436; }
QLineEdit { padding: 10px; border: 2px solid #dfe6e9; border-radius: 8px; background: white; }
QPushButton { padding: 10px 20px; background-color: #0984e3; color: white; border-radius: 8px; font-weight: bold; }
QPushButton:hover { background-color: #0771c1; }
QTableWidget { background-color: white; border-radius: 10px; border: 1px solid #dcdde1; }
QHeaderView::section { background-color: #f8f9fa; padding: 10px; border: none; font-weight: bold; }
"""

def test_db_connection():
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
        print(f"Error de conexión: {e}")
        return None

class ClienteCRUDStandalone(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        
        header = QLabel("Módulo de Clientes (Modo Diagnóstico)")
        header.setStyleSheet("font-size: 22px; font-weight: bold; color: #2f3640; margin-bottom: 15px;")
        layout.addWidget(header)
        
        # Tabla
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Nombre", "Apellido", "Teléfono", "Correo"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        layout.addWidget(self.table)
        
        # Botón de carga
        self.btn_load = QPushButton("🔄 Cargar Datos desde DB")
        self.btn_load.clicked.connect(self.load_data)
        layout.addWidget(self.btn_load)
        
        self.load_data()

    def load_data(self):
        conn = test_db_connection()
        if not conn:
            QMessageBox.critical(self, "Error", "No se pudo conectar a la base de datos.")
            return
        
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT id, nombre, apellido, telefono, correo FROM clientes")
            rows = cursor.fetchall()
            
            self.table.setRowCount(0)
            for i, row in enumerate(rows):
                self.table.insertRow(i)
                for j, val in enumerate(row):
                    self.table.setItem(i, j, QTableWidgetItem(str(val)))
            conn.close()
        except Exception as e:
            QMessageBox.warning(self, "Error de Datos", f"Detalle: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLE)
    
    window = QMainWindow()
    window.setWindowTitle("Diagnóstico Mi Tienda")
    window.setCentralWidget(ClienteCRUDStandalone())
    window.resize(900, 600)
    window.show()
    
    print("Ventana mostrada. Entrando al loop de Qt...")
    sys.exit(app.exec())
