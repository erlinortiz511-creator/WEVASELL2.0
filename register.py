import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os


class PantallaRegistro(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#0D1627")
        self.controller = controller

        # Intenta cargar imagen de fondo. Si no existe, plan B y ya, sin drama.
        self.imagen_fondo = None  # guardamos referencia pa' que no se la coma el garbage collector
        ruta_imagen = os.path.join("assets", "registro_bg.png")
        try:
            img = Image.open(ruta_imagen)
            img = img.resize((900, 500))
            self.imagen_fondo = ImageTk.PhotoImage(img)
            fondo_label = tk.Label(self, image=self.imagen_fondo)
            fondo_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception:
            self.config(bg="#0D1627")

        # ── Tarjeta blanca del formulario ──
        frame = tk.Frame(self, bg="white")
        frame.place(x=560, y=40, width=300, height=420)

        tk.Label(frame, text="Crear Cuenta", font=("Arial", 18, "bold"), bg="white").pack(pady=15)

        tk.Label(frame, text="Nombre completo", bg="white").pack(padx=20)
        self.entry_nombre = tk.Entry(frame, width=28)
        self.entry_nombre.pack(pady=5)

        tk.Label(frame, text="Usuario", bg="white").pack(padx=20)
        self.entry_user = tk.Entry(frame, width=28)
        self.entry_user.pack(pady=5)

        tk.Label(frame, text="Contraseña", bg="white").pack(padx=20)
        self.entry_pass = tk.Entry(frame, width=28, show="*")
        self.entry_pass.pack(pady=5)

        tk.Label(frame, text="Teléfono", bg="white").pack(padx=20)
        self.entry_phone = tk.Entry(frame, width=28)
        self.entry_phone.pack(pady=5)

        tk.Label(frame, text="Correo", bg="white").pack(padx=20)
        self.entry_email = tk.Entry(frame, width=28)
        self.entry_email.pack(pady=5)

        tk.Button(
            frame, text="Registrarse", bg="#4CAF50", fg="black",
            width=20, command=self.registrar
        ).pack(pady=15)

        tk.Button(
            frame, text="¿Ya tienes cuenta?", bg="white", fg="#007BFF",
            bd=0, command=lambda: controller.mostrar_pantalla("PantallaLogin")
        ).pack()

    def registrar(self):
        nombre = self.entry_nombre.get().strip()
        usuario = self.entry_user.get().strip()
        contra = self.entry_pass.get().strip()
        telefono = self.entry_phone.get().strip()
        correo = self.entry_email.get().strip()

        if not all([nombre, usuario, contra, telefono, correo]):
            messagebox.showwarning(
                "Faltan datos",
                "Llena todos los campos, causa. Ni Deadpool se salta pasos así nomás."
            )
            return

        # TODO: aquí va tu lógica real (base de datos / json / lo que use el equipo)
        messagebox.showinfo(
            "Éxito",
            f"Cuenta creada para {nombre}. Bienvenido al caos organizado de WaveSell."
        )
        self.controller.mostrar_pantalla("PantallaLogin")