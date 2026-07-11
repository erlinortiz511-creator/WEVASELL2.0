import tkinter as tk
from tkinter import messagebox
 
try:
    from PIL import Image, ImageTk
except ImportError:
    Image = ImageTk = None
 
 
class PantallaLogin(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#0D1627")
        self.controller = controller
 
        if Image is not None:
            try:
                imagen = Image.open("Image.jpg").resize((350, 350))
                self.fondo = ImageTk.PhotoImage(imagen)
                lbl_fondo = tk.Label(self, image=self.fondo)
                lbl_fondo.place(x=-200, y=-25, relwidth=1, relheight=1)
                lbl_fondo.config(bg="#0D1627")
            except Exception as e:
                print("No se pudo cargar Image.jpg:", e)
 
        tk.Label(
            self, text="Bienvenido de vuelta", font=("Arial", 24, "bold"),
            bg="#0D1627", fg="white"
        ).pack(pady=20)
 
        caja = tk.Frame(self, bg="white")
        caja.place(x=790, y=150, width=300, height=380)
 
        tk.Label(caja, text="Iniciar Sesión", font=("Arial", 18, "bold"), bg="white").pack(pady=20)
 
        tk.Label(caja, text="Usuario", bg="white").pack(anchor="w", padx=20)
        self.entry_usuario = tk.Entry(caja, width=28)
        self.entry_usuario.pack(pady=8)
 
        tk.Label(caja, text="Contraseña", bg="white").pack(anchor="w", padx=20)
        self.entry_pass = tk.Entry(caja, width=28, show="*")
        self.entry_pass.pack(pady=8)
 
        tk.Button(
            caja, text="Iniciar Sesión", bg="#4CAF50", fg="white",
            width=20, command=self.validar_login
        ).pack(pady=25)

        tk.Button(
    caja, text="Registrarse", bg="#0522FF", fg="white",
    width=20, command=lambda: self.controller.mostrar_pantalla("PantallaRegistro")
).pack(pady=1)
    def validar_login(self):
        usuario = self.entry_usuario.get()
        clave = self.entry_pass.get()
        if usuario == "admin" and clave == "123":
            self.controller.mostrar_pantalla("PantallaClientes")
        elif usuario == "" and clave == "":
            messagebox.showwarning("no hay ventana", "No hay ventana disponible")
        else:
            messagebox.showerror("Error", "Credenciales incorrectas")
 

