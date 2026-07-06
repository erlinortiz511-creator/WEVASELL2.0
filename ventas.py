import tkinter as tk
from tkinter import ttk

try:
    from PIL import Image, ImageTk
except ImportError:
    Image = ImageTk = None


class ventas(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#f0f0f0")
        self.controller = controller

        # Variables de gráficas
        self.categorias = ["Ventas", "Inventario", "Servicios", "Devoluciones"]
        self.colores = ["#2E8B57", "#4682B4", "#DAA520", "#B22222"]
        self.valores_iniciales = [45, 25, 15, 15]

        verde = "#2F4F4F"
        gris = "#2F4F4F"

        self.total_venta = 0.0

        # ---------- MENÚ LATERAL ----------
        menu = tk.Frame(self, bg=gris, width=180)
        menu.pack(side="left", fill="y")

        tk.Label(
            menu, text="WaveSell", bg=verde, fg="white",
            font=("Arial", 15, "bold")
        ).pack(pady=20)

        if Image is not None and ImageTk is not None:
            try:
                imagen = Image.open("Image.jpg").resize((150, 150))
                self._imagen_fondo = ImageTk.PhotoImage(imagen)
                lbl_fondo = tk.Label(menu, image=self._imagen_fondo)
                lbl_fondo.place(x=0, y=200, relwidth=1, relheight=1)
                lbl_fondo.config(bg="#2F4F4F")
            except Exception:
                pass
            

        botones = [
            ("Clientes", "PantallaClientes"),
            ("Ventas", "PantallaVentas"),
            ("Dashboard y POS", "PantallaDashboard"),
            ("Inventario", "PantallaInventario"),
            ("Reportes y Notificaciones", "PantallaReportes"),
            ("Backup y Configuración", "PantallaConfig"),
        ]
        for texto, destino in botones:
            tk.Button(
                menu, text=texto, fg="white", width=18, bg="gray",
                command=lambda d=destino: self.controller.mostrar_pantalla(d)
            ).pack(pady=5)

        # ---------- ÁREA PRINCIPAL ----------
        contenido = tk.Frame(self, bg="white")
        contenido.pack(fill="both", expand=True)

        tk.Label(
            contenido, text="Sistema de Ventas", bg="white",
            fg="#2F4F4F", font=("Arial", 15, "bold")
        ).pack(pady=10)

        # Información de venta
        frame = tk.LabelFrame(contenido, text="Nueva Venta", padx=10, pady=10)
        frame.pack(fill="x", padx=20)

        tk.Label(frame, text="Producto:").grid(row=0, column=0, sticky="w")
        self.producto = tk.Entry(frame, width=25)
        self.producto.grid(row=0, column=1)

        tk.Label(frame, text="Cantidad:").grid(row=1, column=0, sticky="w")
        self.cantidad = tk.Entry(frame, width=25)
        self.cantidad.grid(row=1, column=1)

        tk.Label(frame, text="Precio unitario:").grid(row=2, column=0, sticky="w")
        self.precio = tk.Entry(frame, width=25)
        self.precio.grid(row=2, column=1)

        tk.Button(
            frame, text="Agregar", bg="#2F4F4F", fg="white",
            command=self.agregar_producto
        ).grid(row=3, column=1, pady=10)

        # Tabla
        columnas = ("Producto", "Cantidad", "Precio")
        self.tabla = ttk.Treeview(
            contenido, columns=columnas, show="headings", height=8
        )
        for col in columnas:
            self.tabla.heading(col, text=col)
        self.tabla.pack(fill="x", padx=20, pady=15)

        # Datos de ejemplo (opcional, puedes quitarlos)
        self.tabla.insert("", "end", values=("Laptop HP", "1", "$750"))
        self.tabla.insert("", "end", values=("Mouse USB", "2", "$20"))
        self.total_venta = 750 + 40  # refleja los datos de ejemplo

        self.lbl_total = tk.Label(
            contenido, text=f"Total: ${self.total_venta:.2f}",
            fg="#2F4F4F", bg="white", font=("Arial", 12, "bold")
        )
        self.lbl_total.pack()

        tk.Button(
            contenido, text="Cobrar", bg="#2F4F4F", fg="white",
            width=15, command=self.cobrar
        ).pack(pady=10)

    def agregar_producto(self):
        """Valida y agrega una fila real a la tabla, actualizando el total."""
        nombre = self.producto.get().strip()
        cant_txt = self.cantidad.get().strip()
        precio_txt = self.precio.get().strip()

        if not nombre or not cant_txt or not precio_txt:
            return  # Aquí podrías lanzar un messagebox de error si quieres

        try:
            cantidad = int(cant_txt)
            precio = float(precio_txt)
        except ValueError:
            return  # Datos no numéricos, ignoramos (o avisamos al usuario)

        subtotal = cantidad * precio
        self.tabla.insert("", "end", values=(nombre, cantidad, f"${precio:.2f}"))

        self.total_venta += subtotal
        self.lbl_total.config(text=f"Total: ${self.total_venta:.2f}")

        # Limpiar los campos para la siguiente entrada
        self.producto.delete(0, tk.END)
        self.cantidad.delete(0, tk.END)
        self.precio.delete(0, tk.END)

    def cobrar(self):
        """Cierra la venta actual: limpia tabla y reinicia el total."""
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        self.total_venta = 0.0
        self.lbl_total.config(text=f"Total: ${self.total_venta:.2f}")