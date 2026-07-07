import tkinter as tk
from tkinter import Image,ttk
try:
    from PIL import Image, ImageTk
except ImportError:
    Image = ImageTk = None


class PantallaInventario(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
  # ---------- MENÚ LATERAL ----------
        verde = "#0D1627"
        gris = "#0D1627"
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
        # (texto_boton, nombre_de_la_clase_destino)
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
        
        # ---------- CONTENIDO ----------
        contenido = tk.Frame(self, bg="#f4f6f8")
        contenido.pack(side="left", fill="both", expand=True)

        tk.Label(contenido, text="INVENTARIO", bg="#f4f6f8", fg="#2F4F4F",
                 font=("Segoe UI", 24, "bold")).pack(pady=20)

        cards = tk.Frame(contenido, bg="#f4f6f8")
        cards.pack(fill="x", padx=20)
        for titulo, valor in [("Productos", "245"), ("Stock Bajo", "12"), ("Categorías", "8")]:
            card = tk.Frame(cards, bg="white", bd=1, relief="solid")
            card.pack(side="left", padx=10, ipadx=30, ipady=10)
            tk.Label(card, text=titulo, bg="white", fg="gray", font=("Segoe UI", 10)).pack()
            tk.Label(card, text=valor, bg="white", fg="#2F4F4F", font=("Segoe UI", 18, "bold")).pack()

        frame_tabla = tk.Frame(contenido, bg="white", bd=1, relief="solid")
        frame_tabla.pack(fill="both", expand=True, padx=20, pady=10)

        tabla = ttk.Treeview(
            frame_tabla,
            columns=("codigo", "producto", "categoria", "stock", "precio"),
            show="headings"
        )
        for col, texto, ancho in [
            ("codigo", "Código", 100), ("producto", "Producto", 250),
            ("categoria", "Categoría", 180), ("stock", "Stock", 100), ("precio", "Precio", 120)
        ]:
            tabla.heading(col, text=texto)
            tabla.column(col, width=ancho)
        tabla.pack(fill="both", expand=True, padx=10, pady=10)

        datos = [
            ("P001", "Laptop HP 15", "Informática", "8", "$750"),
            ("P002", "Audífonos Sony", "Audio", "15", "$120"),
            ("P003", "Mouse Wireless", "Accesorios", "30", "$25"),
            ("P004", "Teclado Mecánico", "Accesorios", "18", "$45"),
            ("P005", "Monitor LG 24", "Monitores", "6", "$180"),
        ]
        for fila in datos:
            tabla.insert("", "end", values=fila)

        tk.Label(
            contenido, text="Productos con poco stock: Monitor LG 24",
            bg="#f4f6f8", fg="red", font=("Segoe UI", 11, "bold")
        ).pack(pady=10)