# Consigna: aplicar desenfoque gaussiano con kernel 3x3 y convolucion manual.
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import numpy as np

def ajustar_tamano(imagen, max_ancho=420, max_alto=360):
    copia = imagen.copy()
    copia.thumbnail((max_ancho, max_alto))
    return copia

ventana = tk.Tk()
ventana.title("Ejercicio 18 - Desenfoque gaussiano")
ventana.configure(bg="#102A43")

ruta = filedialog.askopenfilename(
    parent=ventana,
    title="Seleccione una imagen",
    filetypes=[("Imagenes", "*.jpg *.jpeg *.png *.bmp")]
)

if ruta:
    try:
        original = Image.open(ruta).convert("L")
        matriz = np.array(original, dtype=float)
        alto, ancho = matriz.shape
        salida = matriz.copy()

        kernel = np.array([
            [1, 2, 1],
            [2, 4, 2],
            [1, 2, 1]
        ], dtype=float) / 16

        # Convolucion manual desde la segunda fila y columna hasta el borde anterior.
        for y in range(1, alto - 1):
            for x in range(1, ancho - 1):
                suma = 0
                for ky in range(3):
                    for kx in range(3):
                        suma += matriz[y + ky - 1, x + kx - 1] * kernel[ky, kx]
                salida[y, x] = suma

        filtrada = Image.fromarray(np.uint8(np.clip(salida, 0, 255)))
        tk_original = ImageTk.PhotoImage(ajustar_tamano(original))
        tk_filtrada = ImageTk.PhotoImage(ajustar_tamano(filtrada))

        tk.Label(ventana, text="Imagen original", bg="#102A43", fg="white").grid(row=0, column=0, padx=10, pady=10)
        tk.Label(ventana, text="Desenfoque gaussiano", bg="#102A43", fg="white").grid(row=0, column=1, padx=10, pady=10)
        tk.Label(ventana, image=tk_original, bg="#102A43").grid(row=1, column=0, padx=10, pady=10)
        tk.Label(ventana, image=tk_filtrada, bg="#102A43").grid(row=1, column=1, padx=10, pady=10)
        ventana.imagenes = [tk_original, tk_filtrada]
        ventana.mainloop()
    except Exception as error:
        messagebox.showerror("Error", str(error), parent=ventana)
        ventana.destroy()
else:
    ventana.destroy()
