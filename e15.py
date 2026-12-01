# Consigna: crear el espejo horizontal de una imagen en escala de grises.
from PIL import Image,ImageOps
from tkinter import Tk,filedialog
root=Tk(); root.withdraw()
ruta=filedialog.askopenfilename(title="Seleccione una imagen",filetypes=[("Imagenes","*.jpg *.jpeg *.png *.bmp")])
root.destroy()
if ruta:
    imagen=Image.open(ruta).convert("L")
    ImageOps.mirror(imagen).show()
else: print("No se selecciono ninguna imagen.")
