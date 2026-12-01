# Consigna: juego Piedra, Papel o Tijera contra la computadora con marcador.
import tkinter as tk
import random
AZUL="#102A43"; CELESTE="#38BDF8"; TURQUESA="#2DD4BF"; BLANCO="#FFFFFF"
opciones=["Piedra","Papel","Tijera"]; puntos_j=0; puntos_pc=0; empates=0
def jugar(eleccion):
    global puntos_j,puntos_pc,empates
    pc=random.choice(opciones)
    if eleccion==pc: texto.set(f"Empate: ambos eligieron {pc}."); empates+=1
    elif (eleccion=="Piedra" and pc=="Tijera") or (eleccion=="Papel" and pc=="Piedra") or (eleccion=="Tijera" and pc=="Papel"):
        texto.set(f"Ganaste! Vos: {eleccion} - Computadora: {pc}."); puntos_j+=1
    else: texto.set(f"Gana la computadora. Vos: {eleccion} - Computadora: {pc}."); puntos_pc+=1
    marcador.set(f"Jugador: {puntos_j}    Computadora: {puntos_pc}    Empates: {empates}")
def reiniciar():
    global puntos_j,puntos_pc,empates
    puntos_j=puntos_pc=empates=0; marcador.set("Jugador: 0    Computadora: 0    Empates: 0")
    texto.set("Elegí una opcion para jugar.")
ventana=tk.Tk(); ventana.title("Piedra, Papel o Tijera"); ventana.geometry("480x330"); ventana.configure(bg=AZUL); ventana.resizable(False,False)
tk.Label(ventana,text="PIEDRA, PAPEL O TIJERA",bg=AZUL,fg=CELESTE,font=("Arial",19,"bold")).pack(pady=22)
tk.Label(ventana,text="Elegí tu jugada:",bg=AZUL,fg=BLANCO).pack()
fila=tk.Frame(ventana,bg=AZUL); fila.pack(pady=15)
for opcion in opciones:
    tk.Button(fila,text=opcion,command=lambda x=opcion:jugar(x),bg=TURQUESA,fg=AZUL,relief="flat",padx=12,pady=10).pack(side="left",padx=6)
texto=tk.StringVar(value="Elegí una opcion para jugar.")
tk.Label(ventana,textvariable=texto,bg=AZUL,fg=BLANCO,wraplength=430).pack(pady=18)
marcador=tk.StringVar(value="Jugador: 0    Computadora: 0    Empates: 0")
tk.Label(ventana,textvariable=marcador,bg=AZUL,fg=CELESTE,font=("Arial",11,"bold")).pack(pady=7)
tk.Button(ventana,text="Reiniciar marcador",command=reiniciar,bg=CELESTE,fg=AZUL,relief="flat",padx=15,pady=7).pack()
ventana.mainloop()
