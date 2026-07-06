import tkinter as tk
from time import strftime

def actualizar_reloj():
    fecha_hora_actual = strftime('%d/%m/%Y %H:%M:%S')
    
    etiqueta.config(text=fecha_hora_actual)
    
    etiqueta.after(1000, actualizar_reloj)

ventana = tk.Tk()
ventana.title("Reloj y Fecha Actual")
ventana.geometry("300x100")

etiqueta = tk.Label(ventana, font=('Helvetica', 20), fg='black')
etiqueta.pack(pady=25)


actualizar_reloj()

# Mantenemos la ventana abierta
ventana.mainloop()
