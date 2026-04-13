# gui/dashboard.py
import tkinter as tk
from tkinter import ttk, messagebox
from db.conexion import get_connection
import datetime

class Dashboard(tk.Toplevel):
    """
    Dashboard simple con estadísticas:
    - Total ventas (suma total de facturas)
    - Ventas del mes actual
    - Cantidad de clientes
    - Cantidad de productos (y productos con stock bajo)
    - Últimas 5 facturas
    """

    def __init__(self, master=None):
        super().__init__(master)
        self.title("Dashboard - Estadísticas")
        self.geometry("900x520")
        self.resizable(True, True)

        top_frame = tk.Frame(self, padx=10, pady=10)
        top_frame.pack(fill="x")

        # Tarjetas rápidas
        self.var_total_ventas = tk.StringVar(value="0.00")
        self.var_ventas_mes = tk.StringVar(value="0.00")
        self.var_clientes = tk.StringVar(value="0")
        self.var_productos = tk.StringVar(value="0")
        self.var_stock_bajo = tk.StringVar(value="0")

        card_frame = tk.Frame(top_frame)
        card_frame.pack(fill="x", pady=(0,10))

        self._crear_tarjeta(card_frame, "Total Ventas (todas)", self.var_total_ventas, 0)
        self._crear_tarjeta(card_frame, "Ventas Este Mes", self.var_ventas_mes, 1)
        self._crear_tarjeta(card_frame, "Total Clientes", self.var_clientes, 2)
        self._crear_tarjeta(card_frame, "Total Productos", self.var_productos, 3)
        self._crear_tarjeta(card_frame, "Productos Stock Bajo (<5)", self.var_stock_bajo, 4)

        # Treeview últimas facturas
        ttk.Label(self, text="Últimas 8 facturas", font=("Arial", 11)).pack(pady=(6,0))
        cols = ("id", "fecha", "cliente", "vendedor", "total")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=10)
        for c in cols:
            self.tree.heading(c, text=c.capitalize())
            self.tree.column(c, anchor="center")
        self.tree.pack(fill="both", expand=True, padx=10, pady=8)

        # Botón refrescar
        btn_frame = tk.Frame(self, padx=10, pady=6)
        btn_frame.pack(fill="x")
        tk.Button(btn_frame, text="Refrescar", command=self.cargar_datos).pack(side="right")

        # Cargar
        self.cargar_datos()

    def _crear_tarjeta(self, parent, titulo, var, column):
        frame = tk.Frame(parent, bd=1, relief="groove", padx=10, pady=10)
        frame.grid(row=0, column=column, padx=6, sticky="n")
        tk.Label(frame, text=titulo, font=("Arial", 9)).pack()
        tk.Label(frame, textvariable=var, font=("Arial", 14, "bold")).pack()

    def cargar_datos(self):
        try:
            conn = get_connection()
            cur = conn.cursor()

            # Total ventas
            cur.execute("SELECT IFNULL(SUM(total),0) FROM facturas")
            total_ventas = cur.fetchone()[0] or 0.0
            self.var_total_ventas.set(f"{float(total_ventas):.2f}")

            # Ventas mes actual
            hoy = datetime.date.today()
            primer_dia = hoy.replace(day=1)
            cur.execute("SELECT IFNULL(SUM(total),0) FROM facturas WHERE fecha >= %s AND fecha < %s",
                        (primer_dia.strftime("%Y-%m-%d"), (hoy + datetime.timedelta(days=1)).strftime("%Y-%m-%d")))
            ventas_mes = cur.fetchone()[0] or 0.0
            self.var_ventas_mes.set(f"{float(ventas_mes):.2f}")

            # Total clientes
            cur.execute("SELECT COUNT(*) FROM clientes")
            clientes = cur.fetchone()[0] or 0
            self.var_clientes.set(str(clientes))

            # Total productos
            cur.execute("SELECT COUNT(*) FROM productos")
            productos = cur.fetchone()[0] or 0
            self.var_productos.set(str(productos))

            # Productos con stock bajo (<5)
            cur.execute("SELECT COUNT(*) FROM productos WHERE stock < 5")
            stock_bajo = cur.fetchone()[0] or 0
            self.var_stock_bajo.set(str(stock_bajo))

            # Últimas 8 facturas (join para datos)
            cur.execute("""
                SELECT f.id, f.fecha, CONCAT(c.nombre,' ',c.apellido) AS cliente,
                       CONCAT(v.nombre,' ',v.apellido) AS vendedor, f.total
                FROM facturas f
                JOIN clientes c ON f.cliente_id = c.id
                JOIN vendedores v ON f.vendedor_id = v.id
                ORDER BY f.fecha DESC
                LIMIT 8
            """)
            filas = cur.fetchall()

            # Limpiar tree
            for r in self.tree.get_children():
                self.tree.delete(r)
            for row in filas:
                # formatear fecha y total
                self.tree.insert("", "end", values=(row[0], str(row[1]), row[2], row[3], f"{float(row[4]):.2f}"))

            cur.close()
            conn.close()

        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar estadísticas.\n{e}")
