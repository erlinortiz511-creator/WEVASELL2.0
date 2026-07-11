import tkinter as tk
import math
from tkinter import Image,ttk, font

try:
    from PIL import Image, ImageTk
except ImportError:
    Image = ImageTk = None

class PantallaDashboard(tk.Frame):
    

    def __init__(self, parent, controller):
        super().__init__(parent, bg="#f0f0f0")
        self.controller = controller

        # Variables de gráficas
        self.categorias = ["Ventas", "Inventario", "Servicios", "Devoluciones"]
        self.colores = ["#2E8B57", "#4682B4", "#DAA520", "#B22222"]
        self.valores_iniciales = [45, 25, 15, 15]
        # Cada categoría vive en una StringVar: editar la tarjeta = editar la gráfica
        self.vars_categorias = [tk.StringVar(value=str(v)) for v in self.valores_iniciales]

        # Colores generales
        verde = "#2F4F4F"
        gris = "#2F4F4F"
# ---------- MENÚ LATERAL ----------
        verde = "#0D1627"
        gris = "#0D1627"
        menu = tk.Frame(self, bg=gris, width=180)
        menu.pack(side="left", fill="y")

        tk.Label(menu, text="WaveSell", bg=verde, fg="white",
                 font=("Arial", 15, "bold")).pack(pady=20)

        # (texto_boton, nombre_de_la_clase_destino)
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
            ("Backup y Configuración", "PantallaConfig"),
        ]
        for texto, destino in botones:
            tk.Button(
                menu, text=texto, fg="white", width=18, bg="gray",
                command=lambda d=destino: self.controller.mostrar_pantalla(d)
            ).pack(pady=5)
          
        # ---------- Tarjetas de estadísticas ----------
        tarjeta_estadisticas = tk.Frame(self, bg="#FAFAFA")
        tarjeta_estadisticas.pack(pady=20, padx=20, fill="both", expand=True)

        titulo_de_la_tarjeta = tk.Label(
            tarjeta_estadisticas, text="Tarjeta de estadistica",
            bg="#2F4F4F", fg="#FFFFFF", font=("Arial", "20", "bold")
        )
        titulo_de_la_tarjeta.pack(anchor="w", padx=20, pady=20)

        def solo_numeros(texto):
            return texto == "" or texto.isdigit()

        validador = (self.register(solo_numeros), "%P")

        def crear_tarjeta(parent, titulo, variable, color_fondo):
            tarjeta = tk.Frame(parent, bg=color_fondo, bd=2, relief="ridge", padx=10, pady=10)
            fuente_valor = font.Font(size=18, weight="bold")

            lbl_titulo = tk.Label(tarjeta, text=titulo, bg=color_fondo, fg="white", font=("Arial", 12))
            lbl_titulo.pack(anchor="w")

            # El "rectángulo" ya no es un Label mudo, es un Entry: editas aquí, se mueve la torta
            entrada_valor = tk.Entry(
                tarjeta, textvariable=variable, width=6, justify="center",
                font=fuente_valor, bg=color_fondo, fg="white", insertbackground="white",
                relief="flat", validate="key", validatecommand=validador
            )
            entrada_valor.pack(anchor="center", pady=(5, 0))

            return tarjeta

        # ---------- Layout general del dashboard ----------
        dashboard = tk.Frame(self, bg="#f0f0f0")
        dashboard.pack(fill="both", expand=True, padx=20, pady=20)

        # Contenedor principal del dashboard
        contenedor = tk.Frame(dashboard, bg="#f0f0f0")
        contenedor.pack(side="left", fill="y", padx=(0, 20))

        for i, nombre in enumerate(self.categorias):
            t = crear_tarjeta(contenedor, nombre, self.vars_categorias[i], self.colores[i])
            t.grid(row=0, column=i, padx=10, pady=10, sticky="nsew")

        contenedor.grid_columnconfigure(tuple(range(len(self.categorias))), weight=1)

        # ---------- Gráfica ----------
        grafica_frame = tk.Frame(dashboard, bg="white")
        grafica_frame.pack(side="left", fill="both", expand=True)

        panel = tk.Frame(grafica_frame, width=200, bg="#f1eaea")
        panel.pack(side="left", fill="y")
        panel.pack_propagate(False)

        self.canvas_grafica = tk.Canvas(grafica_frame, width=550, height=450, bg="white")
        self.canvas_grafica.pack(side="left")

        tk.Label(panel, text="Leyenda", bg="#f1eaea", fg="#2F4F4F",
                 font=("Arial", 12, "bold")).pack(anchor="w", padx=10, pady=(15, 5))

        for i, nombre in enumerate(self.categorias):
            fila = tk.Frame(panel, bg="#f1eaea")
            fila.pack(anchor="w", padx=10, pady=4, fill="x")
            tk.Label(fila, text="●", bg="#f1eaea", fg=self.colores[i],
                     font=("Arial", 14, "bold")).pack(side="left")
            tk.Label(fila, text=nombre, bg="#f1eaea", fg=self.colores[i],
                     font=("Arial", 10, "bold")).pack(side="left", padx=5)

        tk.Label(panel, text="Edita el valor\ndirecto en la tarjeta ↑", bg="#f1eaea",
                 fg="#718096", font=("Arial", 9), justify="left").pack(anchor="w", padx=10, pady=20)

        tk.Button(panel, text="Actualizar Gráfica", bg="#2E8B57", fg="white",
                  command=self.dibujar_grafica).pack(pady=10, padx=10, fill="x", side="bottom")

        # Cada tarjeta avisa sola cuando cambia: no hace falta picarle a nada
        for var in self.vars_categorias:
            var.trace_add("write", lambda *args: self.dibujar_grafica())

        self.dibujar_grafica()

        

        

    def dibujar_grafica(self):
        self.canvas_grafica.delete("all")

        valores = []
        for var in self.vars_categorias:
            texto = var.get()
            valores.append(int(texto) if texto.isdigit() else 0)

        total = sum(valores)
        if total == 0:
            self.canvas_grafica.create_text(275, 225, text="Ingresa al menos un valor mayor a 0",
                                             font=("Arial", 13, "bold"))
            return

        x0, y0, x1, y1 = 60, 60, 340, 340
        angulo_inicio = 0

        for i, valor in enumerate(valores):
            if valor == 0:
                continue
            extension = (valor / total) * 360
            self.canvas_grafica.create_arc(x0, y0, x1, y1, start=angulo_inicio, extent=extension,
                                            fill=self.colores[i], outline="white", width=2)

            angulo_medio = math.radians(angulo_inicio + extension / 2)
            cx = (x0 + x1) / 2
            cy = (y0 + y1) / 2
            radio = (x1 - x0) / 2
            tx = cx + (radio * 0.65) * math.cos(angulo_medio)
            ty = cy - (radio * 0.65) * math.sin(angulo_medio)
            porcentaje = f"{(valor / total) * 100:.1f}%"
            self.canvas_grafica.create_text(tx, ty, text=porcentaje, fill="white", font=("Arial", 10, "bold"))

            angulo_inicio += extension

        leyenda_x = 380
        leyenda_y = 80
        for i, nombre in enumerate(self.categorias):
            self.canvas_grafica.create_rectangle(leyenda_x, leyenda_y, leyenda_x + 20, leyenda_y + 20,
                                                  fill=self.colores[i], outline="")
            self.canvas_grafica.create_text(leyenda_x + 30, leyenda_y + 10, text=f"{nombre} ({valores[i]})",
                                             anchor="w", font=("Arial", 11))
            leyenda_y += 35

        self.canvas_grafica.create_text(200, 30, text="Distribución General", font=("Arial", 16, "bold"))