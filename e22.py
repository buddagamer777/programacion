# Consigna: cifrar y descifrar con Vigenere usando el abecedario espanol con Ñ.
# Se mantienen espacios, signos y mayusculas/minusculas.
import tkinter as tk
from tkinter import messagebox
AZUL="#102A43"; CELESTE="#38BDF8"; TURQUESA="#2DD4BF"; BLANCO="#FFFFFF"
ABC="ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
def vigenere(texto,clave,descifrar=False):
    clave="".join(c for c in clave.upper() if c in ABC)
    if not clave: raise ValueError("La clave debe contener letras.")
    salida=""; posicion=0
    for c in texto:
        letra=c.upper()
        if letra in ABC:
            mov=ABC.index(clave[posicion%len(clave)])*(-1 if descifrar else 1)
            nueva=ABC[(ABC.index(letra)+mov)%len(ABC)]
            salida+=nueva if c.isupper() else nueva.lower(); posicion+=1
        else: salida+=c
    return salida
def procesar():
    try: resultado.set(vigenere(texto.get("1.0",tk.END).rstrip("\n"),clave.get(),modo.get()=="descifrar"))
    except ValueError as error: messagebox.showerror("Error",str(error))
ventana=tk.Tk(); ventana.title("Cifrado Vigenere"); ventana.geometry("500x410"); ventana.configure(bg=AZUL)
tk.Label(ventana,text="CIFRADO VIGENERE",bg=AZUL,fg=CELESTE,font=("Arial",20,"bold")).pack(pady=18)
tk.Label(ventana,text="Mensaje:",bg=AZUL,fg=BLANCO).pack()
texto=tk.Text(ventana,height=5,width=46); texto.pack(pady=8)
fila=tk.Frame(ventana,bg=AZUL); fila.pack(pady=8)
tk.Label(fila,text="Clave:",bg=AZUL,fg=BLANCO).pack(side="left",padx=5)
clave=tk.Entry(fila,width=15); clave.pack(side="left")
modo=tk.StringVar(value="cifrar")
tk.Radiobutton(fila,text="Cifrar",variable=modo,value="cifrar",bg=AZUL,fg=BLANCO,selectcolor=AZUL).pack(side="left",padx=4)
tk.Radiobutton(fila,text="Descifrar",variable=modo,value="descifrar",bg=AZUL,fg=BLANCO,selectcolor=AZUL).pack(side="left",padx=4)
tk.Button(ventana,text="Procesar",command=procesar,bg=TURQUESA,fg=AZUL,relief="flat",padx=20,pady=7).pack(pady=8)
tk.Label(ventana,text="Resultado:",bg=AZUL,fg=CELESTE).pack()
resultado=tk.StringVar()
tk.Label(ventana,textvariable=resultado,bg=BLANCO,fg=AZUL,width=55,height=5,wraplength=450,anchor="nw",justify="left").pack(pady=8)
ventana.mainloop()
