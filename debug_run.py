
# debug_run.py
import sys
import os

print("--- DEBUG START ---")
print(f"Python version: {sys.version}")
print(f"Current Dir: {os.getcwd()}")

try:
    print("Attempting to import PyQt6...")
    from PyQt6.QtWidgets import QApplication, QWidget
    print("PyQt6 imported successfully.")
except Exception as e:
    print(f"FAILED to import PyQt6: {e}")

try:
    print("Attempting to import database modules...")
    import db.conexion
    import db.dao_usuario
    print("Database modules imported successfully.")
except Exception as e:
    print(f"FAILED to import database modules: {e}")

try:
    print("Attempting to import gui_qt modules...")
    import gui_qt.styles
    import gui_qt.login_form
    import gui_qt.main_menu
    print("GUI modules imported successfully.")
except Exception as e:
    print(f"FAILED to import GUI modules: {e}")

print("--- DEBUG END ---")
