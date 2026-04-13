# gui/main_menu.py
import tkinter as tk
from tkinter import messagebox

from gui.cliente_form import ClienteForm
from gui.producto_form import ProductoForm
from gui.vendedor_form import VendedorForm
from gui.factura_form import FacturaForm
from gui.mis_facturas_form import MisFacturasForm     
from gui.user_management_form import UserManagementForm   
from gui.dashboard import Dashboard 

from reports.generador_reportes import GeneradorReportes
 

class MainMenu(tk.Tk):
    def __init__(self, usuario):
        super().__init__()
        self.title("Sistema Tienda Virtual - Menú Principal")
        self.geometry("420x480")
        self.resizable(False, False)

        self.usuario = usuario  # dict {"id","username","rol"}

        tk.Label(self, text=f"Bienvenido {usuario['username']}", font=("Arial", 14)).pack(pady=10)
        tk.Label(self, text=f"Rol: {usuario['rol']}", font=("Arial", 10)).pack()

        tk.Label(self, text="Seleccione una opción", pady=5).pack()

        rol = usuario["rol"]

        # ======================================================================
        #   OPCIONES PARA ADMIN
        # ======================================================================
        if rol == "admin":
            tk.Button(self, text="Gestión de Clientes", width=30,
                      command=self.abrir_clientes).pack(pady=6)

            tk.Button(self, text="Gestión de Productos", width=30,
                      command=self.abrir_productos).pack(pady=6)

            tk.Button(self, text="Gestión de Vendedores", width=30,
                      command=self.abrir_vendedores).pack(pady=6)
            
            tk.Button(self, text="Usuarios (Admin)", width=30, command=self.abrir_gestion_usuarios).pack(pady=6)
            tk.Button(self, text="Dashboard", width=30, command=self.abrir_dashboard).pack(pady=6)

            tk.Button(self, text="Facturación", width=30,
                      command=self.abrir_facturas).pack(pady=6)

            # ---------- BOTONES DE REPORTES ----------
            tk.Label(self, text="Reportes", font=("Arial", 12, "bold")).pack(pady=10)

            tk.Button(self, text="Reporte de Clientes", width=30,
                      command=GeneradorReportes.exportar_clientes).pack(pady=4)

            tk.Button(self, text="Reporte de Productos", width=30,
                      command=GeneradorReportes.exportar_productos).pack(pady=4)

            tk.Button(self, text="Reporte de Vendedores", width=30,
                      command=GeneradorReportes.exportar_vendedores).pack(pady=4)

            tk.Button(self, text="Reporte de Facturas", width=30,
                      command=GeneradorReportes.exportar_facturas).pack(pady=4)

        # ======================================================================
        #   OPCIONES PARA VENDEDOR
        # ======================================================================
        elif rol == "vendedor":

            tk.Button(self, text="Facturación", width=30,
                      command=self.abrir_facturas).pack(pady=12)

            # ---------- REPORTES PARA VENDEDOR --------
            tk.Label(self, text="Reportes", font=("Arial", 12, "bold")).pack(pady=10)

            tk.Button(self, text="Reporte de Productos", width=30,
                      command=GeneradorReportes.exportar_productos).pack(pady=4)

            tk.Button(self, text="Reporte de Facturas", width=30,
                      command=GeneradorReportes.exportar_facturas).pack(pady=4)

        # ======================================================================
        #   OPCIONES PARA CLIENTE
        # ======================================================================
        elif rol == "cliente":
            tk.Button(self, text="Mis Facturas", width=30,
                      command=self.abrir_mis_facturas).pack(pady=20)

        tk.Button(self, text="Salir", width=30, command=self.destroy).pack(pady=25)

    # -------------------------------------------------------
    def abrir_clientes(self):
        ClienteForm(self)

    def abrir_productos(self):
        ProductoForm(self)

    def abrir_vendedores(self):
        VendedorForm(self)

    def abrir_facturas(self):
        FacturaForm(self, usuario_actual=self.usuario)

    def abrir_mis_facturas(self):
        MisFacturasForm(self, usuario=self.usuario)
    
    def abrir_gestion_usuarios(self):
        UserManagementForm(self)

    def abrir_dashboard(self):
        Dashboard(self)