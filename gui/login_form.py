import tkinter as tk
from tkinter import messagebox
from services.auth_service import AuthService
from gui.main_menu import MainMenu

class LoginForm(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Login - Tienda Virtual")
        self.geometry("350x220")

        tk.Label(self, text="Usuario:").pack(pady=5)
        self.txt_user = tk.Entry(self)
        self.txt_user.pack()

        tk.Label(self, text="Contraseña:").pack(pady=5)
        self.txt_pass = tk.Entry(self, show="*")
        self.txt_pass.pack()

        tk.Button(self, text="Ingresar", command=self.iniciar_sesion).pack(pady=15)

    def iniciar_sesion(self):
        username = self.txt_user.get()
        password = self.txt_pass.get()

        usuario = AuthService.login(username, password)

        if usuario:
            messagebox.showinfo("Bienvenido", f"Acceso correcto, Rol: {usuario['rol']}")
            self.destroy()
            MainMenu(usuario).mainloop()
        else:
            messagebox.showerror("Error", "Credenciales incorrectas")
