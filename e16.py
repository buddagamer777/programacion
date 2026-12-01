# Consigna: convertir una imagen a escala de grises usando una formula manual.
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

def ajustar_tamano(imagen, max_ancho=420, max_alto=360):
    copia = imagen.copy()
    copia.thumbnail((max_ancho, max_alto))
    return copia

ventana = tk.Tk()
ventana.title("Ejercicio 16 - Escala de grises")
ventana.configure(bg="#102A43")

ruta = filedialog.askopenfilename(
    parent=ventana,
    title="Seleccione una imagen",
    filetypes=[("Imagenes", "*.jpg *.jpeg *.png *.bmp")]
)

if ruta:
    try:
        original = Image.open(ruta).convert("RGB")
        resultado = Image.new("RGB", original.size)
        pixeles_originales = original.load()
        pixeles_resultado = resultado.load()

        for x in range(original.width):
            for y in range(original.height):
                rojo, verde, azul = pixeles_originales[x, y]
                gris = int(0.299 * rojo + 0.587 * verde + 0.114 * azul)
                pixeles_resultado[x, y] = (gris, gris, gris)

        tk_original = ImageTk.PhotoImage(ajustar_tamano(original))
        tk_resultado = ImageTk.PhotoImage(ajustar_tamano(resultado))

        tk.Label(ventana, text="Imagen original", bg="#102A43", fg="white").grid(row=0, column=0, padx=10, pady=10)
        tk.Label(ventana, text="Escala de grises", bg="#102A43", fg="white").grid(row=0, column=1, padx=10, pady=10)
        tk.Label(ventana, image=tk_original, bg="#102A43").grid(row=1, column=0, padx=10, pady=10)
        tk.Label(ventana, image=tk_resultado, bg="#102A43").grid(row=1, column=1, padx=10, pady=10)
        ventana.imagenes = [tk_original, tk_resultado]
        ventana.mainloop()
    except Exception as error:
        messagebox.showerror("Error", str(error), parent=ventana)
        ventana.destroy()
else:
    ventana.destroy()
