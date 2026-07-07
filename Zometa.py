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
          
        # ---------- Tarjetas de estadísticas ----------
        tarjeta_estadisticas = tk.Frame(self, bg="#FAFAFA")
        tarjeta_estadisticas.pack(pady=20, padx=20, fill="both", expand=True)

        titulo_de_la_tarjeta = tk.Label(
            tarjeta_estadisticas, text="Tarjeta de estadistica",
            bg="#2F4F4F", fg="#FFFFFF", font=("Arial", "20", "bold")
        )
        titulo_de_la_tarjeta.pack(anchor="w", padx=20, pady=20)

        def crear_tarjeta(parent, titulo, valor, color_fondo):
            tarjeta = tk.Frame(parent, bg=color_fondo, bd=2, relief="ridge", padx=10, pady=10)
            fuente_valor = font.Font(size=18, weight="bold")

            lbl_titulo = tk.Label(tarjeta, text=titulo, bg=color_fondo, fg="white", font=("Arial", 12))
            lbl_titulo.pack(anchor="w")

            lbl_valor = tk.Label(tarjeta, text=valor, bg=color_fondo, fg="white", font=fuente_valor)
            lbl_valor.pack(anchor="center", pady=(5, 0))

            return tarjeta

        # ---------- Layout general del dashboard ----------
        dashboard = tk.Frame(self, bg="#f0f0f0")
        dashboard.pack(fill="both", expand=True, padx=20, pady=20)

        # Panel del POS (lado derecho)
        panel_pos = tk.Frame(dashboard, bg="#F4F6F9", width=250)
        panel_pos.pack(side="right", fill="y", padx=15)
        panel_pos.pack_propagate(False)

        # Contenedor principal del dashboard
        contenedor = tk.Frame(dashboard, bg="#f0f0f0")
        contenedor.pack(side="left", fill="y", padx=(0, 20))

        tarjeta1 = crear_tarjeta(contenedor, "Ventas", "1500", "#4CAF50")
        tarjeta2 = crear_tarjeta(contenedor, "Usuarios", "320", "#2196F3")
        tarjeta3 = crear_tarjeta(contenedor, "Pedidos", "87", "#FF9800")

        tarjeta1.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        tarjeta2.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        tarjeta3.grid(row=0, column=2, padx=10, pady=10, sticky="nsew")

        contenedor.grid_columnconfigure((0, 1, 2), weight=1)

        # ---------- Gráfica ----------
        grafica_frame = tk.Frame(dashboard, bg="white")
        grafica_frame.pack(side="left", fill="both", expand=True)

        panel = tk.Frame(grafica_frame, width=200, bg="#f1eaea")
        panel.pack(side="left", fill="y")
        panel.pack_propagate(False)

        self.canvas_grafica = tk.Canvas(grafica_frame, width=550, height=450, bg="white")
        self.canvas_grafica.pack(side="left")

        def solo_numeros(texto):
            return texto == "" or texto.isdigit()

        validador = self.register(solo_numeros)

        self.entradas = []
        for i, nombre in enumerate(self.categorias):
            tk.Label(panel, text=nombre, bg="#f1eaea", fg=self.colores[i],
                     font=("Arial", 11, "bold")).pack(anchor="w", padx=10, pady=(15, 0))
            entrada = tk.Entry(panel, width=15, validate="key",
                                validatecommand=(validador, "%P"))
            entrada.insert(0, str(self.valores_iniciales[i]))
            entrada.pack(anchor="w", padx=10)
            self.entradas.append(entrada)

        tk.Button(panel, text="Actualizar Gráfica", bg="#2E8B57", fg="white",
                  command=self.dibujar_grafica).pack(pady=25, padx=10, fill="x")

        self.dibujar_grafica()

        # ---------- POS ----------
        boton_carrito = tk.Button(panel_pos, text="Carrito de Compras 🛒", font=("Arial", 12))
        boton_carrito.pack(fill="x", padx=10, pady=8)

        frame_pos = tk.Frame(panel_pos, bg="#F4F6F9")
        frame_pos.pack(pady=15, padx=10, fill="x")

        label_filter = tk.Label(frame_pos, text="Buscador de productos")
        label_filter.pack()

        txt_filter = tk.Text(frame_pos, height=1)
        txt_filter.pack()

        combo_products = ttk.Combobox(
            frame_pos,
            values=["producto2 - Cantidad: 4", "producto2 - Cantidad: 10", "otro - Cantidad:10"]
        )
        combo_products.pack(anchor="e", padx=(80, 0), pady=5)

        # ---------- Pantalla de compras realizadas ----------
        pantalla_compras = tk.Frame(self, bg="#F4F6F9")
        pantalla_compras.pack(fill="both", expand=True)

        COLOR_FONDO = "#F4F6F9"
        COLOR_TARJETA = "#FFFFFF"
        COLOR_TEXTO_PRINCIPAL = "#1A1A1A"
        COLOR_TEXTO_SECUNDARIO = "#718096"
        COLOR_PRIMARIO = "#3182CE"
        COLOR_EXITO = "#2F855A"

        FUENTE_TITULO = ("Segoe UI", 16, "bold")
        FUENTE_SUBTITULO = ("Segoe UI", 12, "bold")
        FUENTE_TEXTO = ("Segoe UI", 10)
        FUENTE_BOTON = ("Segoe UI", 10, "bold")

        titulo_pantalla = tk.Label(
            pantalla_compras, text="Mis Compras Realizadas", font=FUENTE_TITULO,
            bg=COLOR_FONDO, fg=COLOR_TEXTO_PRINCIPAL, anchor="w"
        )
        titulo_pantalla.pack(fill="x", padx=25, pady=(20, 10))

        canvas_compras = tk.Canvas(pantalla_compras, bg=COLOR_FONDO, highlightthickness=0)
        scrollbar = ttk.Scrollbar(pantalla_compras, orient="vertical", command=canvas_compras.yview)
        contenedor_compras = tk.Frame(canvas_compras, bg=COLOR_FONDO)

        contenedor_compras.bind(
            "<Configure>",
            lambda e: canvas_compras.configure(scrollregion=canvas_compras.bbox("all"))
        )

        canvas_compras.create_window((0, 0), window=contenedor_compras, anchor="nw")
        canvas_compras.configure(yscrollcommand=scrollbar.set)

        canvas_compras.pack(side="left", fill="both", expand=True, padx=20)
        scrollbar.pack(side="right", fill="y")

        canvas_compras.bind(
            "<Configure>",
            lambda e: canvas_compras.itemconfigure(canvas_compras.find_withtag("all")[0], width=e.width)
        )

        tarjeta_compra = tk.Frame(contenedor_compras, bg=COLOR_TARJETA, bd=0,
                                   highlightbackground="#E2E8F0", highlightthickness=1)
        tarjeta_compra.pack(fill="x", pady=10, ipady=10, ipadx=10)

        fila_header = tk.Frame(tarjeta_compra, bg=COLOR_TARJETA)
        fila_header.pack(fill="x", padx=10, pady=5)

        lbl_id = tk.Label(fila_header, text="Pedido #94827", font=FUENTE_SUBTITULO,
                           bg=COLOR_TARJETA, fg=COLOR_TEXTO_PRINCIPAL)
        lbl_id.pack(side="left")

        lbl_estado = tk.Label(fila_header, text="ENTREGADO", font=FUENTE_BOTON,
                               bg="#E6FFFA", fg=COLOR_EXITO, padx=8, pady=2)
        lbl_estado.pack(side="right")

        lbl_fecha = tk.Label(tarjeta_compra, text="Realizado el: 12 de Junio, 2026",
                              font=FUENTE_TEXTO, bg=COLOR_TARJETA, fg=COLOR_TEXTO_SECUNDARIO)
        lbl_fecha.pack(anchor="w", padx=10, pady=(0, 10))

        separador = tk.Frame(tarjeta_compra, height=1, bg="#E2E8F0")
        separador.pack(fill="x", padx=10, pady=5)

        fila_producto = tk.Frame(tarjeta_compra, bg=COLOR_TARJETA)
        fila_producto.pack(fill="x", padx=10, pady=10)

        lbl_foto_placeholder = tk.Label(fila_producto, text="📦", font=("Segoe UI", 24),
                                         bg="#EDF2F7", width=3, height=1)
        lbl_foto_placeholder.pack(side="left", padx=(0, 10))

        info_texto_frame = tk.Frame(fila_producto, bg=COLOR_TARJETA)
        info_texto_frame.pack(side="left", fill="both")

        lbl_prod_nombre = tk.Label(info_texto_frame, text="Tenis Deportivos Urban Pro",
                                    font=FUENTE_BOTON, bg=COLOR_TARJETA, fg=COLOR_TEXTO_PRINCIPAL)
        lbl_prod_nombre.pack(anchor="w")

        lbl_prod_precio = tk.Label(info_texto_frame, text="Total: $89.99",
                                    font=FUENTE_TEXTO, bg=COLOR_TARJETA, fg=COLOR_TEXTO_PRINCIPAL)
        lbl_prod_precio.pack(anchor="w")

        fila_botones = tk.Frame(tarjeta_compra, bg=COLOR_TARJETA)
        fila_botones.pack(fill="x", padx=10, pady=(10, 0))

        btn_volver_comprar = tk.Button(
            fila_botones, text="Volver a comprar", font=FUENTE_BOTON,
            bg=COLOR_PRIMARIO, fg="white", activebackground="#2B6CB0",
            activeforeground="white", bd=0, padx=12, pady=6, cursor="hand2"
        )
        btn_volver_comprar.pack(side="right")

        btn_detalles = tk.Button(
            fila_botones, text="Ver detalles", font=FUENTE_BOTON,
            bg="#EDF2F7", fg=COLOR_TEXTO_SECUNDARIO, activebackground="#E2E8F0",
            bd=0, padx=12, pady=6, cursor="hand2"
        )
        btn_detalles.pack(side="right", padx=8)

        # Botón Total a Pagar
        boton_total = tk.Button(panel_pos, text="Total a Pagar", font=("Arial", 12))
        boton_total.pack(fill="x", padx=10, pady=8)

        # Botón Cobrar
        boton_cobrar = tk.Button(panel_pos, text="Cobrar", font=("Arial", 12), bg="green", fg="white")
        boton_cobrar.pack(fill="x", padx=10, pady=8)

        # Botón Cancelar
        boton_cancelar = tk.Button(panel_pos, text="Cancelar", font=("Arial", 12), bg="red", fg="white")
        boton_cancelar.pack(fill="x", padx=10, pady=8)

        # Botón Descuentos
        boton_descuentos = tk.Button(panel_pos, text="Descuentos", font=("Arial", 12), bg="orange")
        boton_descuentos.pack(fill="x", padx=10, pady=8)

    def dibujar_grafica(self):
        self.canvas_grafica.delete("all")

        valores = []
        for entrada in self.entradas:
            texto = entrada.get()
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