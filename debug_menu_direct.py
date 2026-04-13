
import sys
from PyQt6.QtWidgets import QApplication
from gui_qt.main_menu import ModernMainMenu

def test_menu():
    app = QApplication(sys.argv)
    dummy_user = {"id": 1, "username": "admin", "rol": "admin"}
    try:
        print("Instanciando menú...")
        window = ModernMainMenu(dummy_user)
        print("Mostrando menú...")
        window.show()
        print("Entrando en loop...")
        sys.exit(app.exec())
    except Exception as e:
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_menu()
