# Consigna: importar una imagen y rotarla 90 grados a la derecha, a la izquierda o 180 grados.
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

def ajustar_tamano(imagen, max_ancho=420, max_alto=360):
    copia = imagen.copy()
    copia.thumbnail((max_ancho, max_alto))
    return copia

ventana = tk.Tk()
ventana.title("Ejercicio 17 - Rotar imagen")
ventana.configure(bg="#102A43")

ruta = filedialog.askopenfilename(
    parent=ventana,
    title="Seleccione una imagen",
    filetypes=[("Imagenes", "*.jpg *.jpeg *.png *.bmp")]
)

if ruta:
    try:
        original = Image.open(ruta)
        opcion = tk.simpledialog.askstring(
            "Rotacion", "Escriba derecha, izquierda o 180:", parent=ventana
        ) if hasattr(tk, "simpledialog") else None

        if opcion is None:
            from tkinter import simpledialog
            opcion = simpledialog.askstring("Rotacion", "Escriba derecha, izquierda o 180:", parent=ventana)

        if opcion:
            opcion = opcion.lower().strip()
            if opcion == "derecha":
                rotada = original.rotate(-90, expand=True)
            elif opcion == "izquierda":
                rotada = original.rotate(90, expand=True)
            elif opcion == "180":
                rotada = original.rotate(180, expand=True)
            else:
                messagebox.showerror("Error", "Opcion no valida.", parent=ventana)
                ventana.destroy()
                raise SystemExit

            tk_original = ImageTk.PhotoImage(ajustar_tamano(original))
            tk_rotada = ImageTk.PhotoImage(ajustar_tamano(rotada))
            tk.Label(ventana, text="Original", bg="#102A43", fg="white").grid(row=0, column=0, padx=10, pady=10)
            tk.Label(ventana, text="Imagen rotada", bg="#102A43", fg="white").grid(row=0, column=1, padx=10, pady=10)
            tk.Label(ventana, image=tk_original, bg="#102A43").grid(row=1, column=0, padx=10, pady=10)
            tk.Label(ventana, image=tk_rotada, bg="#102A43").grid(row=1, column=1, padx=10, pady=10)
            ventana.imagenes = [tk_original, tk_rotada]
            ventana.mainloop()
        else:
            ventana.destroy()
    except SystemExit:
        pass
    except Exception as error:
        messagebox.showerror("Error", str(error), parent=ventana)
        ventana.destroy()
else:
    ventana.destroy()
