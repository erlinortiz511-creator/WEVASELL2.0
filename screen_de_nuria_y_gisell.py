import tkinter as tk
from tkinter import Image,ttk
from time import strftime

try:
    from PIL import Image, ImageTk
except ImportError:
    Image = ImageTk = None
    
class PantallaConfig(tk.Frame):
    

    def __init__(self, parent, controller):
        super().__init__(parent, bg="#f1eaea")
        self.controller = controller

        # Colores locales de esta pantalla
        self.verde = "#2E8B57"
        self.gris = "#2F4F4F"
        self.azul = "#4682B4"
        self.fondo = "#f1eaea"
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
           
        self.usuarios = [
            ("U001", "Carlos López", "carlos.l", "Administrador", "Activo"),
            ("U002", "María García", "maria.g", "Empleado", "Inactivo"),
        ]

        self._crear_pestanas()

    # ── Helpers de construcción visual ──────────────────────
    def _crear_tabla(self, frame, columnas, anchos, datos):
        tabla = ttk.Treeview(frame, columns=columnas, show="headings", height=8)
        for i, col in enumerate(columnas):
            tabla.heading(col, text=col)
            tabla.column(col, width=anchos[i], anchor="center")
        for fila in datos:
            tabla.insert("", "end", values=fila)
        tabla.pack(padx=10, pady=5, fill="x")
        return tabla

    def _crear_form(self, frame, campos):
        contenedor = tk.Frame(frame, bg=self.fondo)
        contenedor.pack(padx=10, pady=5, fill="x")
        columna = 0
        for etiqueta, ancho in campos:
            tk.Label(contenedor, text=etiqueta, bg=self.fondo, fg=self.azul).grid(
                row=0, column=columna, sticky="w", padx=5)
            tk.Entry(contenedor, width=ancho).grid(row=0, column=columna + 1, padx=5)
            columna += 2

    def _crear_botones(self, frame, botones):
        contenedor = tk.Frame(frame, bg=self.fondo)
        contenedor.pack(pady=6)
        for texto, color in botones:
            tk.Button(contenedor, text=texto, bg=color, fg="white", width=16).pack(
                side="left", padx=5)

    # ── Construcción de las pestañas ────────────────────────
    def _crear_pestanas(self):
        pestanas = ttk.Notebook(self)
        pestanas.pack(fill="both", expand=True, padx=10, pady=10)

        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("TNotebook.Tab", background=self.gris, foreground="white",
                          padding=[12, 6], font=("Arial", 10, "bold"))
        estilo.map("TNotebook.Tab", background=[("selected", self.verde)])

        self._tab_usuarios(pestanas)
        self._tab_backup(pestanas)
        self._tab_config(pestanas)

    def _tab_usuarios(self, pestanas):
        tab = tk.Frame(pestanas, bg=self.fondo)
        pestanas.add(tab, text="Usuarios")

        tk.Label(tab, text="Gestión de Usuarios", bg=self.fondo, fg=self.azul,
                 font=("Arial", 13, "bold")).pack(anchor="w", padx=10, pady=(10, 5))
        #aaser que se guarde todo y se muestre en pantalla de usuarios
        self._crear_botones(tab, [("Actualizar Lista", self.azul)])
        
        self._crear_tabla(tab, ("ID", "Nombre", "Usuario", "Rol", "Estado"),
                           (60, 180, 130, 130, 90), self.usuarios)
        self._crear_form(tab, [("Nombre:", 20), ("Usuario:", 20)])
        self._crear_botones(tab, [("Agregar Usuario", self.verde),
                                   ("Eliminar Usuario", self.gris)])

    def _tab_backup(self, pestanas):
        tab = tk.Frame(pestanas, bg=self.fondo)
        pestanas.add(tab, text="Backup")

        tk.Label(tab, text="Copias de Seguridad", bg=self.fondo, fg=self.azul,
                 font=("Arial", 13, "bold")).pack(anchor="w", padx=10, pady=(10, 5))

        self._crear_tabla(tab, ("Fecha y Hora", "Archivo", "Tamaño"),
                           (180, 260, 100),
                           [("2026-06-25 08:00", "backup_20260625.json", "2.3 MB")])
        self._crear_botones(tab, [("Crear Backup", self.verde),
                                   ("Restaurar Backup", self.azul)])

    def _tab_config(self, pestanas):
        tab = tk.Frame(pestanas, bg=self.fondo)
        pestanas.add(tab, text="Configuración")

        tk.Label(tab, text="Datos de la Empresa", bg=self.fondo, fg=self.azul,
                 font=("Arial", 13, "bold")).pack(anchor="w", padx=10, pady=(10, 5))

        frame_cfg = tk.Frame(tab, bg=self.fondo)
        frame_cfg.pack(padx=10, pady=5)

        datos_empresa = [
            ("Nombre:", "Mi Empresa S.A."),
            ("RFC:", "MEM123456ABC"),
            ("Dirección:", "Calle Principal #100"),
            ("Teléfono:", "555-0000"),
            ("Email:", "contacto@miempresa.com"),
        ]

        for fila, (etiqueta, valor) in enumerate(datos_empresa):
            tk.Label(frame_cfg, text=etiqueta, bg=self.fondo, fg=self.azul, width=20,
                     anchor="w").grid(row=fila, column=0, pady=4)
            entrada = tk.Entry(frame_cfg, width=35)
            entrada.insert(0, valor)
            entrada.grid(row=fila, column=1, padx=5)


    def actualizar_reloj(self, tab):
        fecha_hora_actual = strftime('%d/%m/%Y %H:%M:%S')

        etiqueta.config(text=fecha_hora_actual)

        etiqueta.after(1000, self.actualizar_reloj, tab)
        etiqueta = tk.Label(tab, font=('Helvetica', 20), fg='black')
        etiqueta.pack(pady=25)

        self._crear_botones(tab, [("Guardar Configuración", self.verde)])