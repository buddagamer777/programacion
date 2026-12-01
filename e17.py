# Consigna: rotar una imagen 90 grados a la derecha, 90 a la izquierda o 180 grados.
from PIL import Image
from tkinter import Tk,filedialog,simpledialog,messagebox
root=Tk(); root.withdraw()
ruta=filedialog.askopenfilename(title="Seleccione una imagen",filetypes=[("Imagenes","*.jpg *.jpeg *.png *.bmp")])
if ruta:
    try:
        imagen=Image.open(ruta)
        opcion=simpledialog.askstring("Rotacion","Escriba derecha, izquierda o 180:")
        if opcion:
            opcion=opcion.lower().strip()
            if opcion=="derecha": rotada=imagen.rotate(-90,expand=True)
            elif opcion=="izquierda": rotada=imagen.rotate(90,expand=True)
            elif opcion=="180": rotada=imagen.rotate(180,expand=True)
            else: rotada=None; messagebox.showerror("Error","Opcion no valida.")
            if rotada: imagen.show(title="Original"); rotada.show(title="Rotada")
    except Exception as error: messagebox.showerror("Error",str(error))
else: print("No se selecciono ninguna imagen.")
root.destroy()
