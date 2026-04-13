# gui/producto_form.py
import tkinter as tk
from tkinter import messagebox, ttk
from db.dao_producto import ProductoDAO


class ProductoForm(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Gestión de Productos")
        self.geometry("700x420")
        self.resizable(False, False)

        self.frame_inputs = tk.Frame(self, padx=10, pady=10)
        self.frame_inputs.pack(fill="x")

        tk.Label(self.frame_inputs, text="Nombre:").grid(row=0, column=0, sticky="w")
        self.entry_nombre = tk.Entry(self.frame_inputs, width=30)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=4)

        tk.Label(self.frame_inputs, text="Precio:").grid(row=0, column=2, sticky="w")
        self.entry_precio = tk.Entry(self.frame_inputs, width=12)
        self.entry_precio.grid(row=0, column=3, padx=5, pady=4)

        tk.Label(self.frame_inputs, text="Stock:").grid(row=0, column=4, sticky="w")
        self.entry_stock = tk.Entry(self.frame_inputs, width=8)
        self.entry_stock.grid(row=0, column=5, padx=5, pady=4)

        btn_frame = tk.Frame(self.frame_inputs)
        btn_frame.grid(row=1, column=0, columnspan=6, pady=(8,0))

        tk.Button(btn_frame, text="Agregar", command=self.agregar_producto).pack(side="left", padx=6)
        tk.Button(btn_frame, text="Refrescar", command=self.cargar_productos).pack(side="left", padx=6)
        tk.Button(btn_frame, text="Eliminar", command=self.eliminar_producto).pack(side="left", padx=6)

        # Treeview
        columns = ("id", "nombre", "precio", "stock")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=12)
        for col in columns:
            self.tree.heading(col, text=col.capitalize())
            self.tree.column(col, anchor="center")
        self.tree.pack(padx=10, pady=10, fill="both", expand=True)

        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)

        self.cargar_productos()

    def validar_campos(self):
        nombre = self.entry_nombre.get().strip()
        precio = self.entry_precio.get().strip()
        stock = self.entry_stock.get().strip()
        if not nombre or not precio or not stock:
            return False, "Complete todos los campos."
        try:
            precio_val = float(precio)
            stock_val = int(stock)
            if precio_val < 0 or stock_val < 0:
                return False, "Precio y stock deben ser valores positivos."
        except ValueError:
            return False, "Precio debe ser numérico y stock entero."
        return True, ""

    def agregar_producto(self):
        ok, msg = self.validar_campos()
        if not ok:
            messagebox.showwarning("Validación", msg)
            return

        nombre = self.entry_nombre.get().strip()
        precio = float(self.entry_precio.get().strip())
        stock = int(self.entry_stock.get().strip())

        producto_id = ProductoDAO.insertar(nombre, precio, stock)
        if producto_id:
            messagebox.showinfo("Éxito", "Producto agregado correctamente.")
            self.limpiar_campos()
            self.cargar_productos()
        else:
            messagebox.showerror("Error", "No se pudo agregar el producto.")

    def cargar_productos(self):
        for r in self.tree.get_children():
            self.tree.delete(r)
        productos = ProductoDAO.listar()
        for p in productos:
            # Esperamos que p sea (id, nombre, precio, stock)
            self.tree.insert("", "end", values=p)

    def on_tree_select(self, event):
        sel = self.tree.selection()
        if sel:
            vals = self.tree.item(sel[0], "values")
            self.entry_nombre.delete(0, tk.END)
            self.entry_nombre.insert(0, vals[1])
            self.entry_precio.delete(0, tk.END)
            self.entry_precio.insert(0, vals[2])
            self.entry_stock.delete(0, tk.END)
            self.entry_stock.insert(0, vals[3])

    def eliminar_producto(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Eliminar", "Seleccione un producto para eliminar.")
            return
        vals = self.tree.item(sel[0], "values")
        producto_id = vals[0]
        confirm = messagebox.askyesno("Confirmar", f"¿Eliminar producto ID {producto_id}?")
        if not confirm:
            return
        rows = ProductoDAO.actualizar_stock  # just to reference in case of existing method
        # usamos la misma DAO para borrar si la implementas; por ahora creamos una llamada directa:
        try:
            # si tienes un método eliminar en ProductoDAO, mejor usarlo. Aquí hacemos un simple intento:
            from db.conexion import get_connection
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM productos WHERE id = %s", (producto_id,))
            conn.commit()
            cursor.close()
            conn.close()
            messagebox.showinfo("Eliminar", "Producto eliminado correctamente.")
            self.cargar_productos()
            self.limpiar_campos()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo eliminar el producto.\n{e}")

    def limpiar_campos(self):
        self.entry_nombre.delete(0, tk.END)
        self.entry_precio.delete(0, tk.END)
        self.entry_stock.delete(0, tk.END)

