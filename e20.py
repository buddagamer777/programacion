# Consigna: interfaz grafica para cifrar y descifrar mensajes con Cesar.
import tkinter as tk
from tkinter import messagebox
AZUL="#102A43"; CELESTE="#38BDF8"; TURQUESA="#2DD4BF"; BLANCO="#FFFFFF"
def cesar(texto,clave):
    salida=""
    for c in texto:
        if "a"<=c<="z": salida+=chr((ord(c)-97+clave)%26+97)
        elif "A"<=c<="Z": salida+=chr((ord(c)-65+clave)%26+65)
        else: salida+=c
    return salida
def procesar():
    try:
        clave=int(entrada_clave.get())
        if modo.get()=="descifrar": clave=-clave
        resultado.set(cesar(entrada_texto.get("1.0",tk.END).rstrip("\n"),clave))
    except ValueError: messagebox.showerror("Error","La clave debe ser un entero.")
ventana=tk.Tk(); ventana.title("Cifrado Cesar"); ventana.geometry("500x410"); ventana.configure(bg=AZUL)
tk.Label(ventana,text="CIFRADO CESAR",bg=AZUL,fg=CELESTE,font=("Arial",20,"bold")).pack(pady=18)
tk.Label(ventana,text="Mensaje:",bg=AZUL,fg=BLANCO).pack()
entrada_texto=tk.Text(ventana,height=5,width=46); entrada_texto.pack(pady=8)
fila=tk.Frame(ventana,bg=AZUL); fila.pack(pady=8)
tk.Label(fila,text="Desplazamiento:",bg=AZUL,fg=BLANCO).pack(side="left",padx=5)
entrada_clave=tk.Entry(fila,width=6,justify="center"); entrada_clave.insert(0,"3"); entrada_clave.pack(side="left")
modo=tk.StringVar(value="cifrar")
tk.Radiobutton(fila,text="Cifrar",variable=modo,value="cifrar",bg=AZUL,fg=BLANCO,selectcolor=AZUL).pack(side="left",padx=5)
tk.Radiobutton(fila,text="Descifrar",variable=modo,value="descifrar",bg=AZUL,fg=BLANCO,selectcolor=AZUL).pack(side="left",padx=5)
tk.Button(ventana,text="Procesar",command=procesar,bg=TURQUESA,fg=AZUL,relief="flat",padx=20,pady=7).pack(pady=8)
tk.Label(ventana,text="Resultado:",bg=AZUL,fg=CELESTE).pack()
resultado=tk.StringVar()
tk.Label(ventana,textvariable=resultado,bg=BLANCO,fg=AZUL,width=55,height=5,wraplength=450,anchor="nw",justify="left").pack(pady=8)
ventana.mainloop()
