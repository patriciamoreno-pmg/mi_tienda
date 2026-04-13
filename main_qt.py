
# main_qt.py
import sys
import traceback
from PyQt6.QtWidgets import QApplication, QStackedWidget, QMainWindow, QMessageBox
from gui_qt.login_form import ModernLogin
from gui_qt.main_menu import ModernMainMenu
from gui_qt.styles import MAIN_STYLE

def exception_hook(exctype, value, tb):
    """Captura errores fatales y los muestra en una ventana para que no se cierre en silencio."""
    error_msg = "".join(traceback.format_exception(exctype, value, tb))
    print(error_msg)
    # Intentar mostrar el error en un mensaje
    if QApplication.instance():
        QMessageBox.critical(None, "Error Fatal del Sistema", 
                           f"Se ha producido un error inesperado:\n\n{error_msg}")
    sys.exit(1)

sys.excepthook = exception_hook

class AppController(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mi Tienda - Sistema de Gestión")
        self.resize(1280, 800)
        
        # Central widget is a StackedWidget to swap between Login and MainMenu
        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)
        
        # Initialize Login View
        self.login_view = ModernLogin()
        self.main_view = None
        
        self.stack.addWidget(self.login_view)
        
        # Signals
        self.login_view.login_success.connect(self.show_main_menu)
        
        # Show login
        self.stack.setCurrentWidget(self.login_view)

    def show_main_menu(self):
        try:
            # Create the main menu context-on-demand
            if not self.main_view:
                self.main_view = ModernMainMenu()
                self.stack.addWidget(self.main_view)
            
            self.stack.setCurrentWidget(self.main_view)
            self.showMaximized()
        except Exception as e:
            # Si falla al cargar el menú principal, atrapamos el error aquí también
            error_details = traceback.format_exc()
            print(error_details)
            QMessageBox.critical(self, "Error al Cargar Menú", 
                               f"No se pudo cargar el panel principal:\n\n{error_details}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(MAIN_STYLE)
    
    controller = AppController()
    controller.show()
    
    sys.exit(app.exec())
