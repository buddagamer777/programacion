# Consigna: voltear horizontalmente una imagen convertida a escala de grises.
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import numpy as np

def ajustar_tamano(imagen, max_ancho=420, max_alto=360):
    copia = imagen.copy()
    copia.thumbnail((max_ancho, max_alto))
    return copia

ventana = tk.Tk()
ventana.title("Ejercicio 13 - Espejo en escala de grises")
ventana.configure(bg="#102A43")

ruta = filedialog.askopenfilename(
    parent=ventana,
    title="Seleccione una imagen",
    filetypes=[("Imagenes", "*.jpg *.jpeg *.png *.bmp")]
)

if ruta:
    try:
        original = Image.open(ruta).convert("L")
        matriz = np.array(original)
        filas, columnas = matriz.shape

        # Intercambiar manualmente los pixeles de los extremos de cada fila.
        for i in range(filas):
            for j in range(columnas // 2):
                aux = matriz[i, j]
                otro = columnas - 1 - j
                matriz[i, j] = matriz[i, otro]
                matriz[i, otro] = aux

        resultado = Image.fromarray(matriz)
        tk_original = ImageTk.PhotoImage(ajustar_tamano(original))
        tk_resultado = ImageTk.PhotoImage(ajustar_tamano(resultado))

        tk.Label(ventana, text="Imagen original", bg="#102A43", fg="white").grid(row=0, column=0, padx=10, pady=10)
        tk.Label(ventana, text="Espejo horizontal", bg="#102A43", fg="white").grid(row=0, column=1, padx=10, pady=10)
        tk.Label(ventana, image=tk_original, bg="#102A43").grid(row=1, column=0, padx=10, pady=10)
        tk.Label(ventana, image=tk_resultado, bg="#102A43").grid(row=1, column=1, padx=10, pady=10)
        ventana.imagenes = [tk_original, tk_resultado]
        ventana.mainloop()
    except Exception as error:
        messagebox.showerror("Error", str(error), parent=ventana)
        ventana.destroy()
else:
    ventana.destroy()
