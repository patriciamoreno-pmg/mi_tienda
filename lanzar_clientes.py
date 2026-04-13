# e:\MaterialApoyo\Python\mi_tienda_Tkinter\lanzar_clientes.py
import sys
import os
import traceback
from PyQt6.QtWidgets import QApplication, QMainWindow

# Aseguramos que el login no detenga la app
def main():
    try:
        app = QApplication(sys.argv)
        
        # Importamos los componentes
        from gui_qt.styles import MAIN_STYLE
        from gui_qt.cliente_form import ClientCRUD
        
        app.setStyleSheet(MAIN_STYLE)
        
        # Creamos una ventana principal simple para contener el CRUD
        window = QMainWindow()
        window.setWindowTitle("Gestión de Clientes - Vista Previa")
        window.resize(1000, 700)
        
        # Insertamos el módulo de clientes
        cliente_view = ClientCRUD()
        window.setCentralWidget(cliente_view)
        
        window.show()
        sys.exit(app.exec())
        
    except Exception as e:
        # Si algo falla, lo guardamos en un log para saber exactamente qué fue
        with open("error_clientes.log", "w") as f:
            f.write(traceback.format_exc())
        print(f"Error detectado: {e}")

if __name__ == "__main__":
    main()
