# Consigna: aplicar desenfoque gaussiano con kernel 3x3 y convolucion manual.
from PIL import Image
from tkinter import Tk,filedialog,messagebox
import numpy as np
root=Tk(); root.withdraw()
ruta=filedialog.askopenfilename(title="Seleccione una imagen",filetypes=[("Imagenes","*.jpg *.jpeg *.png *.bmp")])
root.destroy()
if ruta:
    try:
        original=np.array(Image.open(ruta).convert("L"),dtype=float)
        alto,ancho=original.shape; salida=original.copy()
        kernel=np.array([[1,2,1],[2,4,2],[1,2,1]],dtype=float)/16
        for y in range(1,alto-1):
            for x in range(1,ancho-1):
                suma=0
                for ky in range(3):
                    for kx in range(3): suma+=original[y+ky-1,x+kx-1]*kernel[ky,kx]
                salida[y,x]=suma
        Image.fromarray(np.uint8(np.clip(salida,0,255))).show(title="Desenfoque gaussiano")
    except Exception as error: messagebox.showerror("Error",str(error))
else: print("No se selecciono ninguna imagen.")
