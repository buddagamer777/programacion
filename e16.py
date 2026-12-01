# Consigna: convertir una imagen a escala de grises usando una formula manual.
from PIL import Image
from tkinter import Tk,filedialog
root=Tk(); root.withdraw()
ruta=filedialog.askopenfilename(title="Seleccione una imagen",filetypes=[("Imagenes","*.jpg *.jpeg *.png *.bmp")])
root.destroy()
if ruta:
    imagen=Image.open(ruta).convert("RGB"); pix=imagen.load()
    for x in range(imagen.width):
        for y in range(imagen.height):
            r,g,b=pix[x,y]; gris=int(0.299*r+0.587*g+0.114*b)
            pix[x,y]=(gris,gris,gris)
    imagen.show()
else: print("No se selecciono ninguna imagen.")
