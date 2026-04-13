# gui/factura_form.py
import tkinter as tk
from tkinter import ttk, messagebox
from db.dao_cliente import ClienteDAO
from db.dao_producto import ProductoDAO
from db.dao_vendedor import VendedorDAO
from db.dao_factura import FacturaDAO

class FacturaForm(tk.Toplevel):
    def __init__(self, master=None, usuario_actual=None):
        """
        usuario_actual: dict con datos del usuario logueado (id, username, rol)
        """
        super().__init__(master)
        self.title("Facturación")
        self.geometry("900x600")
        self.resizable(True, True)

        self.usuario_actual = usuario_actual

        top_frame = tk.Frame(self, padx=10, pady=10)
        top_frame.pack(fill="x")

        # Cliente
        tk.Label(top_frame, text="Cliente:").grid(row=0, column=0, sticky="w")
        self.combo_cliente = ttk.Combobox(top_frame, width=50, state="readonly")
        self.combo_cliente.grid(row=0, column=1, padx=6, pady=4, sticky="w")

        # Vendedor
        tk.Label(top_frame, text="Vendedor:").grid(row=0, column=2, sticky="w")
        self.combo_vendedor = ttk.Combobox(top_frame, width=30, state="readonly")
        self.combo_vendedor.grid(row=0, column=3, padx=6, pady=4, sticky="w")

        # Producto selector
        tk.Label(top_frame, text="Producto:").grid(row=1, column=0, sticky="w")
        self.combo_producto = ttk.Combobox(top_frame, width=50, state="readonly")
        self.combo_producto.grid(row=1, column=1, padx=6, pady=4, sticky="w")

        tk.Label(top_frame, text="Cantidad:").grid(row=1, column=2, sticky="w")
        self.entry_cantidad = tk.Entry(top_frame, width=8)
        self.entry_cantidad.grid(row=1, column=3, padx=6, pady=4, sticky="w")

        btn_add = tk.Button(top_frame, text="Agregar item", command=self.agregar_item)
        btn_add.grid(row=1, column=4, padx=6, pady=4)

        # Treeview detalle factura
        cols = ("producto_id", "producto_nombre", "cantidad", "precio_unitario", "subtotal")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=12)
        for c in cols:
            self.tree.heading(c, text=c.replace("_", " ").title())
            self.tree.column(c, anchor="center")
        self.tree.pack(padx=10, pady=10, fill="both", expand=True)

        # Frame inferior con total y botones
        bottom_frame = tk.Frame(self, padx=10, pady=10)
        bottom_frame.pack(fill="x")

        tk.Label(bottom_frame, text="Total:").pack(side="left")
        self.var_total = tk.StringVar(value="0.00")
        tk.Label(bottom_frame, textvariable=self.var_total).pack(side="left", padx=(6,30))

        tk.Button(bottom_frame, text="Guardar Factura", command=self.guardar_factura).pack(side="right", padx=6)
        tk.Button(bottom_frame, text="Quitar Item", command=self.quitar_item).pack(side="right", padx=6)

        # Datos internos
        self.items = []  # lista de tuples (producto_id, cantidad, precio_unitario)
        self.productos_data = {} # id -> (nombre, precio)

        self.cargar_clientes()
        self.cargar_vendedores()
        self.cargar_productos()
        self.set_vendedor_por_usuario()

    def cargar_clientes(self):
        clientes = ClienteDAO.listar()
        self.clientes_map = {}
        values = []
        for c in clientes:
            display = f"{c[0]} - {c[1]} {c[2]}"
            values.append(display)
            self.clientes_map[display] = c[0]
        self.combo_cliente['values'] = values

    def cargar_vendedores(self):
        vendedores = VendedorDAO.listar()
        self.vendedores_map = {}
        values = []
        for v in vendedores:
            display = f"{v[0]} - {v[1]} {v[2]}"
            values.append(display)
            self.vendedores_map[display] = v[0]
            # También guardamos por username si es posible
            if len(v) > 3:
                self.vendedores_map[v[3]] = v[0]
        self.combo_vendedor['values'] = [v for v in self.vendedores_map.keys() if " - " in v]

    def cargar_productos(self):
        productos = ProductoDAO.listar()
        self.productos_map = {}
        values = []
        for p in productos:
            display = f"{p[0]} - {p[1]} (${p[2]})"
            values.append(display)
            self.productos_map[display] = p[0]
            self.productos_data[p[0]] = (p[1], p[2], p[3]) # nombre, precio, stock
        self.combo_producto['values'] = values

    def set_vendedor_por_usuario(self):
        if not self.usuario_actual:
            return
        username = self.usuario_actual.get("username")
        for display, vid in self.vendedores_map.items():
            if " - " in display:
                # Comprobar si el username coincide (esto depende de cómo devuelva listar() los datos)
                # Si no podemos estar seguros, lo dejamos libre o buscamos en el map extendido
                pass
        
        # Intento directo por username si el DAO lo incluyó
        vid = self.vendedores_map.get(username)
        if vid:
            for display in self.combo_vendedor['values']:
                if display.startswith(f"{vid} -"):
                    self.combo_vendedor.set(display)
                    if self.usuario_actual.get("rol") == "vendedor":
                        self.combo_vendedor.configure(state="disabled")
                    break

    def agregar_item(self):
        prod_sel = self.combo_producto.get()
        cant_str = self.entry_cantidad.get()
        
        if not prod_sel or not cant_str:
            messagebox.showwarning("Atención", "Seleccione producto y cantidad")
            return
        
        try:
            cantidad = int(cant_str)
            if cantidad <= 0: raise ValueError()
        except ValueError:
            messagebox.showerror("Error", "Cantidad inválida")
            return
            
        pid = self.productos_map[prod_sel]
        nombre, precio, stock = self.productos_data[pid]
        
        if cantidad > stock:
            messagebox.showerror("Sin stock", f"Stock insuficiente. Disponible: {stock}")
            return
            
        subtotal = cantidad * precio
        
        # Agregar al treeview
        self.tree.insert("", "end", values=(pid, nombre, cantidad, f"{precio:.2f}", f"{subtotal:.2f}"))
        self.items.append((pid, cantidad, precio))
        self.actualizar_total()
        
        # Limpiar
        self.entry_cantidad.delete(0, tk.END)
        
    def quitar_item(self):
        sel = self.tree.selection()
        if not sel: return
        
        for s in sel:
            vals = self.tree.item(s, "values")
            pid = int(vals[0])
            cant = int(vals[2])
            prec = float(vals[3])
            
            # Remover de la lista interna
            for i, item in enumerate(self.items):
                if item[0] == pid and item[1] == cant:
                    self.items.pop(i)
                    break
            
            self.tree.delete(s)
            
        self.actualizar_total()

    def actualizar_total(self):
        total = sum(item[1] * item[2] for item in self.items)
        self.var_total.set(f"{total:.2f}")

    def guardar_factura(self):
        cli_sel = self.combo_cliente.get()
        ven_sel = self.combo_vendedor.get()
        
        if not cli_sel or not ven_sel or not self.items:
            messagebox.showwarning("Atención", "Faltan datos (Cliente, Vendedor o Items)")
            return
            
        cid = self.clientes_map[cli_sel]
        vid = self.vendedores_map[ven_sel]
        
        fid = FacturaDAO.crear_factura(cid, vid, self.items)
        if fid:
            messagebox.showinfo("Éxito", f"Factura #{fid} guardada correctamente")
            self.destroy()
        else:
            messagebox.showerror("Error", "No se pudo guardar la factura")
