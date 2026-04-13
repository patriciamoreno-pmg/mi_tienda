# gui/vendedor_form.py
import tkinter as tk
from tkinter import messagebox, ttk
from db.dao_vendedor import VendedorDAO
from db.dao_usuario import UsuarioDAO

class VendedorForm(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Gestión de Vendedores")
        self.geometry("720x420")
        self.resizable(False, False)

        top_frame = tk.Frame(self, padx=10, pady=10)
        top_frame.pack(fill="x")

        tk.Label(top_frame, text="Nombre:").grid(row=0, column=0, sticky="w")
        self.entry_nombre = tk.Entry(top_frame, width=25)
        self.entry_nombre.grid(row=0, column=1, padx=5)

        tk.Label(top_frame, text="Apellido:").grid(row=0, column=2, sticky="w")
        self.entry_apellido = tk.Entry(top_frame, width=25)
        self.entry_apellido.grid(row=0, column=3, padx=5)

        tk.Label(top_frame, text="Usuario asociado:").grid(row=1, column=0, sticky="w", pady=(8,0))
        self.combo_usuario = ttk.Combobox(top_frame, state="readonly", width=30)
        self.combo_usuario.grid(row=1, column=1, columnspan=3, sticky="w", pady=(8,0))

        btn_frame = tk.Frame(top_frame)
        btn_frame.grid(row=2, column=0, columnspan=4, pady=(10,0))
        tk.Button(btn_frame, text="Agregar", command=self.agregar_vendedor).pack(side="left", padx=6)
        tk.Button(btn_frame, text="Refrescar", command=self.cargar_vendedores).pack(side="left", padx=6)

        # Treeview
        columns = ("id", "nombre", "apellido", "username")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=12)
        for col in columns:
            self.tree.heading(col, text=col.capitalize())
            self.tree.column(col, anchor="center")
        self.tree.pack(padx=10, pady=10, fill="both", expand=True)

        self.cargar_usuarios()
        self.cargar_vendedores()

    def cargar_usuarios(self):
        """
        Pobla el combobox con usuarios disponibles.
        UsuarioDAO no tiene un método listar en el ejemplo anterior; si no existe,
        crea uno similar que devuelva (id, username).
        """
        try:
            # Intentamos usar un método listar en UsuarioDAO (puedes implementarlo en dao_usuario.py)
            usuarios = []
            if hasattr(UsuarioDAO, "listar"):
                usuarios = UsuarioDAO.listar()  # espera [(id, username, ...), ...]
                # Mapear a 'id - username' para mostrar
                self.usuarios_map = {f"{u[0]} - {u[1]}": u[0] for u in usuarios}
                self.combo_usuario['values'] = list(self.usuarios_map.keys())
            else:
                # Si no está listar implementado, intentamos obtener algunas opciones (opcional)
                self.usuarios_map = {}
                self.combo_usuario['values'] = []
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar usuarios: {e}")

    def agregar_vendedor(self):
        nombre = self.entry_nombre.get().strip()
        apellido = self.entry_apellido.get().strip()
        usuario_sel = self.combo_usuario.get().strip()
        if not nombre or not apellido or not usuario_sel:
            messagebox.showwarning("Validación", "Complete todos los campos.")
            return
        usuario_id = self.usuarios_map.get(usuario_sel)
        if not usuario_id:
            messagebox.showerror("Error", "Usuario seleccionado no válido.")
            return
        vid = VendedorDAO.insertar(nombre, apellido, usuario_id)
        if vid:
            messagebox.showinfo("Éxito", "Vendedor agregado.")
            self.entry_nombre.delete(0, tk.END)
            self.entry_apellido.delete(0, tk.END)
            self.cargar_vendedores()
        else:
            messagebox.showerror("Error", "No se pudo agregar el vendedor.")

    def cargar_vendedores(self):
        for r in self.tree.get_children():
            self.tree.delete(r)
        vendedores = VendedorDAO.listar()
        for v in vendedores:
            # Esperamos (id, nombre, apellido, username)
            self.tree.insert("", "end", values=v)
