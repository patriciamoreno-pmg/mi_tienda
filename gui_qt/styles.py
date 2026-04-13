
# gui_qt/styles.py

BLUE_PRIMARY = "#0984e3"
BLUE_HOVER = "#0771c1"
DARK_TEXT = "#2d3436"
LIGHT_BG = "#f0f2f5"
WHITE = "#ffffff"
GRAY_BORDER = "#dfe6e9"
DARK_SIDEBAR = "#2d3436"

MAIN_STYLE = f"""
QMainWindow {{ 
    background-color: {LIGHT_BG}; 
}}

QWidget {{ 
    font-family: 'Segoe UI', Arial; 
    color: {DARK_TEXT}; 
}}

/* CARDS */
QFrame#Card {{
    background-color: {WHITE};
    border-radius: 15px;
    border: 1px solid {GRAY_BORDER};
}}

/* SIDEBAR */
QFrame#Sidebar {{
    background-color: {DARK_SIDEBAR};
    border: none;
}}

QLabel#SidebarTitle {{
    color: {WHITE};
    font-size: 24px;
    font-weight: bold;
    padding: 20px;
}}

/* BUTTONS */
QPushButton#PrimaryBtn, QPushButton#NavBtn {{
    background-color: {BLUE_PRIMARY};
    color: {WHITE};
    border-radius: 12px;
    padding: 10px 20px;
    font-weight: bold;
    font-size: 14px;
    border: none;
}}

QPushButton#PrimaryBtn:hover, QPushButton#NavBtn:hover {{
    background-color: {BLUE_HOVER};
}}

QPushButton#SecondaryBtn {{
    background-color: #636e72;
    color: {WHITE};
    border-radius: 12px;
    padding: 10px 20px;
    font-weight: bold;
    font-size: 14px;
    border: none;
}}

QPushButton#SecondaryBtn:hover {{
    background-color: #2d3436;
}}

QPushButton#DangerBtn {{
    background-color: #d63031;
    color: {WHITE};
    border-radius: 12px;
    padding: 10px 20px;
    font-weight: bold;
    font-size: 14px;
    border: none;
}}

/* INPUTS */
QLineEdit {{
    padding: 10px;
    border: 1px solid {GRAY_BORDER};
    border-radius: 8px;
    background-color: {WHITE};
}}

QLineEdit:focus {{
    border: 2px solid {BLUE_PRIMARY};
}}

/* TABLES */
QTableWidget {{
    background-color: {WHITE};
    border: 1px solid {GRAY_BORDER};
    gridline-color: #f1f2f6;
    border-radius: 10px;
}}

QHeaderView::section {{
    background-color: {BLUE_PRIMARY};
    color: {WHITE};
    padding: 12px;
    font-weight: bold;
    border: none;
}}

QLabel#HeaderTitle {{
    color: {BLUE_PRIMARY};
    font-size: 28px;
    font-weight: bold;
    margin-bottom: 20px;
}}
"""
