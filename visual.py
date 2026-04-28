import os
import tkinter as tk
from tkinter import filedialog, messagebox

def obtener_info_carpeta():
    # Abrir el selector de carpetas
    ruta_carpeta = filedialog.askdirectory()
    
    if not ruta_carpeta:
        return

    total_archivos = 0
    tamano_total = 0

    try:
        # Recorrer la carpeta y subcarpetas
        for ruta_raiz, directorios, archivos in os.walk(ruta_carpeta):
            for nombre in archivos:
                total_archivos += 1
                ruta_completa = os.path.join(ruta_raiz, nombre)
                # Sumar el tamaño (en bytes)
                if os.path.exists(ruta_completa):
                    tamano_total += os.path.getsize(ruta_completa)

        # Convertir bytes a MB para que sea legible
        tamano_mb = tamano_total / (1024 * 1024)
        
        # Actualizar la interfaz
        label_ruta.config(text=f"Carpeta: {ruta_carpeta}")
        label_resultado.config(
            text=f"Archivos encontrados: {total_archivos}\n"
                 f"Tamaño total: {tamano_mb:.2f} MB"
        )
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo leer la carpeta: {e}")

# Configuración de la Ventana Principal
root = tk.Tk()
root.title("Analizador de Carpetas")
root.geometry("400x250")

# Elementos de la Interfaz
instruccion = tk.Label(root, text="Selecciona una carpeta para analizar:", pady=10)
instruccion.pack()

boton_seleccionar = tk.Button(root, text="Buscar Carpeta", command=obtener_info_carpeta, bg="#4CAF50", fg="white")
boton_seleccionar.pack(pady=10)

label_ruta = tk.Label(root, text="", wraplength=350, fg="blue")
label_ruta.pack(pady=5)

label_resultado = tk.Label(root, text="", font=("Arial", 10, "bold"))
label_resultado.pack(pady=20)

root.mainloop()