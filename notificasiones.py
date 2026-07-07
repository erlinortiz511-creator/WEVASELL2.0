import tkinter as tk
from tkinter import Image,ttk


try:
    from PIL import Image, ImageTk
except ImportError:
    Image = ImageTk = None

class PantallaReportes(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        verde = "#2E8B57"
        azul = "#4682B4"
        gris = "#2F4F4F"
 # ---------- MENÚ LATERAL ----------
        verde = "#0D1627"
        gris = "#0D1627"
        menu = tk.Frame(self, bg=gris, width=180)
        menu.pack(side="left", fill="y")

        tk.Label(menu, text="WaveSell", bg=gris, fg="white",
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
        contenido = tk.Frame(self, bg="white")
        contenido.pack(side="left", fill="both", expand=True)

        tk.Label(contenido, text="Reportes y Notificaciones", bg="white",
                 fg=verde, font=("Arial", 15, "bold")).pack(pady=10)

        frame = tk.LabelFrame(contenido, text="Generar Reporte", padx=10, pady=10)
        frame.pack(fill="x", padx=20)

        tk.Label(frame, text="Tipo de reporte:").grid(row=0, column=0, padx=5, pady=5)
        reporte = ttk.Combobox(frame, values=["Diario", "Mensual", "Anual"], width=22)
        reporte.grid(row=0, column=1)
        reporte.current(0)

        tk.Button(frame, text="Generar", bg=azul, fg="white", width=15).grid(row=0, column=2, padx=10)

        columnas = ("Fecha", "Reporte", "Estado")
        tabla = ttk.Treeview(contenido, columns=columnas, show="headings", height=8)
        for col in columnas:
            tabla.heading(col, text=col)
            tabla.column(col, width=180)
        tabla.pack(fill="x", padx=20, pady=15)

        tabla.insert("", "end", values=("01/06/2026", "Ventas Diarias", "Generado"))
        tabla.insert("", "end", values=("15/06/2026", "Ventas Mensuales", "Pendiente"))
        tabla.insert("", "end", values=("30/06/2026", "Reporte Anual", "Generado"))

        notificaciones = tk.LabelFrame(contenido, text="Notificaciones", padx=10, pady=10)
        notificaciones.pack(fill="x", padx=20)
        for texto in [
            "• Nueva venta registrada.",
            "• Producto con poco stock.",
            "• Reporte mensual disponible.",
        ]:
            tk.Label(notificaciones, text=texto, bg="white").pack(anchor="w")

        botones_final = tk.Frame(contenido, bg="white")
        botones_final.pack(pady=10)
        tk.Button(botones_final, text="Exportar", bg=verde, fg="white", width=15).grid(row=0, column=0, padx=10)
        tk.Button(botones_final, text="Actualizar", bg=azul, fg="white", width=15).grid(row=0, column=1, padx=10)