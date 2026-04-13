# gui/user_management_form.py
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from db.dao_usuario import UsuarioDAO

class UserManagementForm(tk.Toplevel):
    """
    Formulario CRUD para usuarios (solo accesible por admin).
    """

    def __init__(self, master=None):
        super().__init__(master)
        self.title("Gestión de Usuarios")
        self.geometry("700x420")
        self.resizable(False, False)

        top_frame = tk.Frame(self, padx=10, pady=10)
        top_frame.pack(fill="x")

        tk.Label(top_frame, text="Usuario:").grid(row=0, column=0, sticky="w")
        self.entry_username = tk.Entry(top_frame, width=25)
        self.entry_username.grid(row=0, column=1, padx=5)

        tk.Label(top_frame, text="Rol:").grid(row=0, column=2, sticky="w")
        self.combo_rol = ttk.Combobox(top_frame, values=["admin", "vendedor", "cliente"], state="readonly", width=18)
        self.combo_rol.grid(row=0, column=3, padx=5)
        self.combo_rol.set("cliente")

        btn_frame = tk.Frame(top_frame)
        btn_frame.grid(row=1, column=0, columnspan=4, pady=(10,0))

        tk.Button(btn_frame, text="Agregar", command=self.agregar_usuario).pack(side="left", padx=6)
        tk.Button(btn_frame, text="Refrescar", command=self.cargar_usuarios).pack(side="left", padx=6)
        tk.Button(btn_frame, text="Actualizar", command=self.actualizar_usuario).pack(side="left", padx=6)
        tk.Button(btn_frame, text="Eliminar", command=self.eliminar_usuario).pack(side="left", padx=6)

        # Treeview
        columnas = ("id", "username", "rol")
        self.tree = ttk.Treeview(self, columns=columnas, show="headings", height=15)
        for col in columnas:
            self.tree.heading(col, text=col.capitalize())
            self.tree.column(col, anchor="center")
        self.tree.pack(padx=10, pady=10, fill="both", expand=True)

        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)

        self.cargar_usuarios()

    # ---------------------
    def cargar_usuarios(self):
        for r in self.tree.get_children():
            self.tree.delete(r)
        users = UsuarioDAO.listar()
        for u in users:
            self.tree.insert("", "end", values=u)

    # ---------------------
    def validar_campos_agregar(self):
        username = self.entry_username.get().strip()
        rol = self.combo_rol.get().strip()
        if not username:
            return False, "El usuario es obligatorio."
        if rol not in ("admin", "vendedor", "cliente"):
            return False, "Rol inválido."
        return True, ""

    def agregar_usuario(self):
        ok, msg = self.validar_campos_agregar()
        if not ok:
            messagebox.showwarning("Validación", msg)
            return
        username = self.entry_username.get().strip()
        rol = self.combo_rol.get().strip()
        # pedir contraseña (simpledialog)
        password = simpledialog.askstring("Contraseña", f"Ingrese la contraseña para '{username}':", show="*")
        if not password:
            messagebox.showwarning("Validación", "Contraseña requerida.")
            return
        uid = UsuarioDAO.insertar(username, password, rol)
        if uid:
            messagebox.showinfo("Éxito", f"Usuario '{username}' creado (ID {uid}).")
            self.limpiar_campos()
            self.cargar_usuarios()
        else:
            messagebox.showerror("Error", "No se pudo crear el usuario. Verifique que el username no exista.")

    # ---------------------
    def on_tree_select(self, event):
        sel = self.tree.selection()
        if sel:
            vals = self.tree.item(sel[0], "values")
            self.entry_username.delete(0, tk.END)
            self.entry_username.insert(0, vals[1])
            self.combo_rol.set(vals[2])

    # ---------------------
    def actualizar_usuario(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Actualizar", "Seleccione un usuario.")
            return
        vals = self.tree.item(sel[0], "values")
        user_id = vals[0]
        username = self.entry_username.get().strip()
        rol = self.combo_rol.get().strip()

        # Preguntar si cambiar contraseña
        cambiar = messagebox.askyesno("Contraseña", "¿Desea cambiar la contraseña de este usuario?")
        pwd = None
        if cambiar:
            from tkinter import simpledialog
            pwd = simpledialog.askstring("Nueva contraseña", "Ingrese nueva contraseña:", show="*")
            if not pwd:
                messagebox.showwarning("Validación", "Contraseña no proporcionada. Operación cancelada.")
                return

        success = UsuarioDAO.actualizar(user_id, username=username, password_plain=pwd, rol=rol)
        if success:
            messagebox.showinfo("Actualizado", "Usuario actualizado correctamente.")
            self.cargar_usuarios()
        else:
            messagebox.showerror("Error", "No se pudo actualizar usuario.")

    # ---------------------
    def eliminar_usuario(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Eliminar", "Seleccione un usuario.")
            return
        vals = self.tree.item(sel[0], "values")
        user_id = vals[0]
        username = vals[1]

        confirmar = messagebox.askyesno("Confirmar", f"¿Eliminar usuario '{username}' (ID {user_id})?")
        if not confirmar:
            return
        ok = UsuarioDAO.eliminar(user_id)
        if ok:
            messagebox.showinfo("Eliminado", "Usuario eliminado correctamente.")
            self.cargar_usuarios()
            self.limpiar_campos()
        else:
            messagebox.showerror("Error", "No se pudo eliminar usuario. Verifique dependencias.")

    # ---------------------
    def limpiar_campos(self):
        self.entry_username.delete(0, tk.END)
        self.combo_rol.set("cliente")
