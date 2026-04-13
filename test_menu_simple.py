
import sys
from PyQt6.QtWidgets import QApplication

print("Testing with QApplication...")
app = QApplication(sys.argv)
try:
    from gui_qt.main_menu import ModernMainMenu
    print("Import successful!")
    u = {"id": 1, "username": "admin", "rol": "admin"}
    m = ModernMainMenu(u)
    print("Instantiation successful!")
    m.show()
    print("Show successful!")
except Exception as e:
    import traceback
    traceback.print_exc()
