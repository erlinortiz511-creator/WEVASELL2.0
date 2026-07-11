import re
import tkinter as tk
from tkinter import ttk, messagebox

try:
    from PIL import Image, ImageTk
except ImportError:
    Image = ImageTk = None

LIMITE_DIGITOS_TELEFONO = 8  # numeros salvadorenos: 8 digitos, ni uno mas ni uno menos


class PantallaClientes(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        verde = "#0D1627"
        gris = "#0D1627"

        # ---------- MENU LATERAL ----------
        menu = tk.Frame(self, bg=gris, width=180)
        menu.pack(side="left", fill="y")

        tk.Label(menu, text="WaveSell", bg=verde, fg="white",
                 font=("Arial", 15, "bold")).pack(pady=20)

        if Image is not None and ImageTk is not None:
            try:
                imagen = Image.open("Image.jpg").resize((150, 150))
                self._imagen_fondo = ImageTk.PhotoImage(imagen)
                lbl_fondo = tk.Label(menu, image=self._imagen_fondo)
                lbl_fondo.place(x=0, y=200, relwidth=1, relheight=1)
                lbl_fondo.config(bg=gris)
            except Exception:
                pass
        botones = [
            ("Clientes", "PantallaClientes"),
            ("Ventas", "ventas"),
            ("Dashboard y POS", "PantallaDashboard"),
            ("Inventario", "PantallaInventario"),
            ("Reportes y Notificaciones", "PantallaReportes"),
            ("Backup y Configuracion", "PantallaConfig"),
        ]
        for texto, destino in botones:
            tk.Button(
                menu, text=texto, fg="white", width=18, bg="gray",
                command=lambda d=destino: self.controller.mostrar_pantalla(d)
            ).pack(pady=5)

        # ---------- CONTENIDO ----------
        contenido = tk.Frame(self, bg="white")
        contenido.pack(side="left", fill="both", expand=True)

        tk.Label(contenido, text="Gestion de Clientes", bg="white",
                 fg=verde, font=("Arial", 15, "bold")).pack(pady=10)

        formulario = tk.LabelFrame(contenido, text="Registrar Cliente", padx=10, pady=10)
        formulario.pack(fill="x", padx=20)

        tk.Label(formulario, text="Nombre:").grid(row=0, column=0, pady=5)
        self.nombre = tk.Entry(formulario, width=30)
        self.nombre.grid(row=0, column=1)

        tk.Label(formulario, text="Telefono:").grid(row=1, column=0, pady=5)
        vcmd = (self.register(self._solo_numeros), "%P")
        self.telefono = tk.Entry(formulario, width=30, validate="key", validatecommand=vcmd)
        self.telefono.grid(row=1, column=1)

        tk.Label(formulario, text="Correo:").grid(row=2, column=0, pady=5)
        self.correo = tk.Entry(formulario, width=30)
        self.correo.grid(row=2, column=1)

        columnas = ("Nombre", "Telefono", "Correo")
        self.tabla = ttk.Treeview(contenido, columns=columnas, show="headings", height=7)
        for col in columnas:
            self.tabla.heading(col, text=col)

        tk.Button(
            formulario, text="Guardar Cliente", bg=verde, fg="white",
            command=self.guardar_cliente
        ).grid(row=3, column=1, pady=10)

        self.tabla.pack(padx=20, pady=20, fill="x")

    def _solo_numeros(self, texto_nuevo):
        # Bloquea la tecla en seco si ya llegaste al tope de digitos
        return (texto_nuevo == "" or texto_nuevo.isdigit()) and len(texto_nuevo) <= LIMITE_DIGITOS_TELEFONO

    def guardar_cliente(self):
        if self.nombre.get().strip() == "":
            return

        telefono = self.telefono.get().strip()
        if telefono == "" or not telefono.isdigit() or len(telefono) != LIMITE_DIGITOS_TELEFONO:
            messagebox.showerror("Error", f"El telefono debe tener exactamente {LIMITE_DIGITOS_TELEFONO} digitos.")
            return

        correo = self.correo.get().strip()
        if correo == "" or not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", correo):
            messagebox.showerror("Error", "El correo no tiene un formato valido.")
            return

        self.tabla.insert("", "end", values=(self.nombre.get(), telefono, correo))
        self.nombre.delete(0, tk.END)
        self.telefono.delete(0, tk.END)
        self.correo.delete(0, tk.END)