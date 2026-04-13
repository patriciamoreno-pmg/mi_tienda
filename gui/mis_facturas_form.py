# gui/mis_facturas_form.py
import tkinter as tk
from tkinter import ttk, messagebox
from db.conexion import get_connection


class MisFacturasForm(tk.Toplevel):
    def __init__(self, master=None, usuario=None):
        super().__init__(master)
        self.title("Mis Facturas")
        self.geometry("780x420")
        self.resizable(False, False)

        if usuario is None or usuario["rol"] != "cliente":
            messagebox.showerror("Acceso denegado", "Este módulo es solo para clientes.")
            self.destroy()
            return

        self.usuario = usuario

        tk.Label(self, text=f"Facturas de: {usuario['username']}",
                 font=("Arial", 14)).pack(pady=10)

        columnas = ("id", "fecha", "total", "vendedor")
        self.tree = ttk.Treeview(self, columns=columnas, show="headings", height=15)

        self.tree.heading("id", text="ID Factura")
        self.tree.heading("fecha", text="Fecha")
        self.tree.heading("total", text="Total")
        self.tree.heading("vendedor", text="Vendedor")

        for col in columnas:
            self.tree.column(col, anchor="center")

        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.cargar_facturas_cliente()

    # ----------------------------------------------------------------

    def cargar_facturas_cliente(self):
        try:
            conn = get_connection()
            cur = conn.cursor()

            # Obtener ID del cliente por username
            cur.execute("""
                SELECT id FROM clientes WHERE correo LIKE %s
            """, (f"{self.usuario['username']}%",))

            row = cur.fetchone()

            if not row:
                messagebox.showinfo("Sin datos", "No se encontró el cliente asociado.")
                cur.close()
                conn.close()
                return

            cliente_id = row[0]

            # Obtener facturas del cliente
            cur.execute("""
                SELECT f.id, f.fecha, f.total,
                       CONCAT(v.nombre, ' ', v.apellido) AS vendedor
                FROM facturas f
                JOIN vendedores v ON f.vendedor_id = v.id
                WHERE f.cliente_id = %s
                ORDER BY f.fecha DESC
            """, (cliente_id,))

            datos = cur.fetchall()

            for r in datos:
                self.tree.insert("", "end", values=r)

            cur.close()
            conn.close()

        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar las facturas.\n{e}")
