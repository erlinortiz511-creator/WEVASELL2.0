import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

try:
    from PIL import Image, ImageTk
except ImportError:
    Image = ImageTk = None

try:
    from fpdf import FPDF
except ImportError:
    FPDF = None


class PantallaReportes(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        verde = "#2E8B57"
        azul = "#4682B4"
        gris = "#2F4F4F"

        # ---------- menu lateral ----------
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

        # ---------- contenido ----------
        contenido = tk.Frame(self, bg="white")
        contenido.pack(side="left", fill="both", expand=True)

        tk.Label(contenido, text="Reportes y Notificaciones", bg="white",
                 fg=verde, font=("Arial", 15, "bold")).pack(pady=10)

        frame = tk.LabelFrame(contenido, text="Generar Reporte", padx=10, pady=10)
        frame.pack(fill="x", padx=20)

        tk.Label(frame, text="Tipo de reporte:").grid(row=0, column=0, padx=5, pady=5)
        self.reporte = ttk.Combobox(frame, values=["Diario", "Mensual", "Anual"], width=22)
        self.reporte.grid(row=0, column=1)
        self.reporte.current(0)

        tk.Button(frame, text="Generar", bg=azul, fg="white", width=15).grid(row=0, column=2, padx=10)

        # tabla de reportes, se guarda como self para poder leerla al exportar
        columnas = ("Fecha", "Reporte", "Estado")
        self.tabla = ttk.Treeview(contenido, columns=columnas, show="headings", height=8)
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=180)
        self.tabla.pack(fill="x", padx=20, pady=15)

        self.tabla.insert("", "end", values=("01/06/2026", "Ventas Diarias", "Generado"))
        self.tabla.insert("", "end", values=("15/06/2026", "Ventas Mensuales", "Pendiente"))
        self.tabla.insert("", "end", values=("30/06/2026", "Reporte Anual", "Generado"))

        # lista de notificaciones, tambien guardada para meterla en el pdf
        self.notificaciones_texto = [
            "Nueva venta registrada.",
            "Producto con poco stock.",
            "Reporte mensual disponible.",
        ]

        notificaciones = tk.LabelFrame(contenido, text="Notificaciones", padx=10, pady=10)
        notificaciones.pack(fill="x", padx=20)
        for texto in self.notificaciones_texto:
            tk.Label(notificaciones, text=f"• {texto}", bg="white").pack(anchor="w")

        botones_final = tk.Frame(contenido, bg="white")
        botones_final.pack(pady=10)

        tk.Button(botones_final, text="Exportar", bg=verde, fg="white", width=15,
                  command=self.exportar_pdf).grid(row=0, column=0, padx=10)
        tk.Button(botones_final, text="Actualizar", bg=azul, fg="white", width=15).grid(row=0, column=1, padx=10)

    def exportar_pdf(self):
        # se ejecuta al apretar el boton exportar, arma el pdf con la tabla y notificaciones
        if FPDF is None:
            messagebox.showerror(
                "Falta fpdf2",
                "No se encontro la libreria fpdf2. Instalala con:\npip install fpdf2"
            )
            return

        pdf = FPDF()
        pdf.add_page()

        # encabezado
        pdf.set_font("helvetica", "B", 16)
        pdf.cell(w=0, h=10, text="WaveSell - Reporte", align="C", new_x="LMARGIN", new_y="NEXT")

        pdf.set_font("helvetica", size=10)
        fecha_generacion = datetime.now().strftime("%d/%m/%Y %H:%M")
        pdf.cell(w=0, h=8, text=f"Generado el: {fecha_generacion}", new_x="LMARGIN", new_y="NEXT")
        pdf.cell(w=0, h=8, text=f"Tipo de reporte seleccionado: {self.reporte.get()}",
                 new_x="LMARGIN", new_y="NEXT")
        pdf.ln(5)

        # tabla de reportes
        pdf.set_font("helvetica", "B", 12)
        pdf.cell(w=0, h=8, text="Historial de Reportes", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(2)

        # encabezados de columna
        pdf.set_font("helvetica", "B", 10)
        anchos = [60, 80, 40]
        encabezados = ("Fecha", "Reporte", "Estado")
        for texto, ancho in zip(encabezados, anchos):
            pdf.cell(w=ancho, h=8, text=texto, border=1)
        pdf.ln()

        # filas, se leen directo del treeview de la pantalla
        pdf.set_font("helvetica", size=10)
        for item_id in self.tabla.get_children():
            valores = self.tabla.item(item_id, "values")
            for valor, ancho in zip(valores, anchos):
                pdf.cell(w=ancho, h=8, text=str(valor), border=1)
            pdf.ln()

        pdf.ln(8)

        # notificaciones
        pdf.set_font("helvetica", "B", 12)
        pdf.cell(w=0, h=8, text="Notificaciones", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(2)

        pdf.set_font("helvetica", size=10)
        for texto in self.notificaciones_texto:
            pdf.cell(w=0, h=7, text=f"- {texto}", new_x="LMARGIN", new_y="NEXT")

        # nombre de archivo con fecha para no pisar reportes anteriores
        nombre_archivo = f"reporte_wavesell_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        pdf.output(nombre_archivo)

        messagebox.showinfo("Exportado", f"Reporte guardado como:\n{nombre_archivo}")