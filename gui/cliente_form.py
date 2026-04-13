# gui/cliente_form.py
import tkinter as tk
from tkinter import ttk, messagebox
from db.dao_cliente import ClienteDAO


class ClienteForm(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Gestión de Clientes")
        self.geometry("720x420")
        self.resizable(False, False)

        # ---------- FRAME SUPERIOR DE FORMULARIO ----------
        frame = tk.Frame(self, padx=10, pady=10)
        frame.pack(fill="x")

        tk.Label(frame, text="Nombre:").grid(row=0, column=0, sticky="w")
        self.entry_nombre = tk.Entry(frame, width=25)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=4)

        tk.Label(frame, text="Apellido:").grid(row=0, column=2, sticky="w")
        self.entry_apellido = tk.Entry(frame, width=25)
        self.entry_apellido.grid(row=0, column=3, padx=5, pady=4)

        tk.Label(frame, text="Teléfono:").grid(row=1, column=0, sticky="w")
        self.entry_telefono = tk.Entry(frame, width=25)
        self.entry_telefono.grid(row=1, column=1, padx=5, pady=4)

        tk.Label(frame, text="Correo:").grid(row=1, column=2, sticky="w")
        self.entry_correo = tk.Entry(frame, width=25)
        self.entry_correo.grid(row=1, column=3, padx=5, pady=4)

        # ---------- BOTONES ----------
        btn_frame = tk.Frame(frame)
        btn_frame.grid(row=2, column=0, columnspan=4, pady=(10,0))

        tk.Button(btn_frame, text="Agregar", command=self.agregar_cliente).pack(side="left", padx=6)
        tk.Button(btn_frame, text="Refrescar", command=self.cargar_clientes).pack(side="left", padx=6)
        tk.Button(btn_frame, text="Eliminar", command=self.eliminar_cliente).pack(side="left", padx=6)

        # ---------- TREEVIEW ----------
        columnas = ("id", "nombre", "apellido", "telefono", "correo")
        self.tree = ttk.Treeview(self, columns=columnas, show="headings", height=12)

        for col in columnas:
            self.tree.heading(col, text=col.capitalize())
            self.tree.column(col, anchor="center")

        self.tree.pack(padx=10, pady=10, fill="both", expand=True)

        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)

        self.cargar_clientes()

    # ============================== VALIDACIONES ==============================

    def validar_campos(self):
        n = self.entry_nombre.get().strip()
        a = self.entry_apellido.get().strip()
        t = self.entry_telefono.get().strip()
        c = self.entry_correo.get().strip()

        if not n or not a or not t or not c:
            return False, "Todos los campos son obligatorios."

        if not t.isdigit():
            return False, "El teléfono solo puede contener números."

        if "@" not in c or "." not in c:
            return False, "El correo electrónico no es válido."

        return True, ""

    # ============================== CRUD ==============================

    def agregar_cliente(self):
        ok, msg = self.validar_campos()
        if not ok:
            messagebox.showwarning("Validación", msg)
            return

        nombre = self.entry_nombre.get().strip()
        apellido = self.entry_apellido.get().strip()
        telefono = self.entry_telefono.get().strip()
        correo = self.entry_correo.get().strip()

        nuevo_id = ClienteDAO.insertar(nombre, apellido, telefono, correo)
        if nuevo_id:
            messagebox.showinfo("Éxito", "Cliente agregado correctamente.")
            self.limpiar_campos()
            self.cargar_clientes()
        else:
            messagebox.showerror("Error", "No se pudo agregar el cliente.")

    def cargar_clientes(self):
        for r in self.tree.get_children():
            self.tree.delete(r)

        clientes = ClienteDAO.listar()
        for c in clientes:
            # Esperado: (id, nombre, apellido, telefono, correo)
            self.tree.insert("", "end", values=c)

    def eliminar_cliente(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Eliminar", "Seleccione un cliente.")
            return

        cliente_id = self.tree.item(sel[0], "values")[0]
        confirmar = messagebox.askyesno("Confirmar",
                                        f"¿Eliminar cliente ID {cliente_id}?")

        if confirmar:
            try:
                from db.conexion import get_connection
                conn = get_connection()
                cur = conn.cursor()
                cur.execute("DELETE FROM clientes WHERE id=%s", (cliente_id,))
                conn.commit()
                cur.close()
                conn.close()
                messagebox.showinfo("Eliminar", "Cliente eliminado correctamente.")
                self.cargar_clientes()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo eliminar.\n{e}")

    # ============================== AUXILIARES ==============================

    def on_tree_select(self, event):
        sel = self.tree.selection()
        if sel:
            vals = self.tree.item(sel[0], "values")
            self.entry_nombre.delete(0, tk.END)
            self.entry_nombre.insert(0, vals[1])
            self.entry_apellido.delete(0, tk.END)
            self.entry_apellido.insert(0, vals[2])
            self.entry_telefono.delete(0, tk.END)
            self.entry_telefono.insert(0, vals[3])
            self.entry_correo.delete(0, tk.END)
            self.entry_correo.insert(0, vals[4])

    def limpiar_campos(self):
        self.entry_nombre.delete(0, tk.END)
        self.entry_apellido.delete(0, tk.END)
        self.entry_telefono.delete(0, tk.END)
        self.entry_correo.delete(0, tk.END)
