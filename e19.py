# Consigna: juego Adivina el numero con interfaz grafica y seis intentos.
# El numero secreto se elige entre 1 y 20.
import tkinter as tk
import random

AZUL = "#102A43"
CELESTE = "#38BDF8"
TURQUESA = "#2DD4BF"
BLANCO = "#FFFFFF"

secreto = random.randint(1, 20)
intentos = 6

def comprobar():
    global intentos
    texto = entrada.get().strip()

    if not texto.isdigit() or not 1 <= int(texto) <= 20:
        estado.set("Ingrese un numero entero entre 1 y 20.")
        return

    numero = int(texto)
    intentos -= 1
    entrada.delete(0, tk.END)

    if numero == secreto:
        estado.set(f"Correcto! Lo adivinaste en {6 - intentos} intento(s).")
        boton.config(state="disabled")
    elif intentos == 0:
        estado.set(f"Se terminaron los intentos. Era el {secreto}.")
        boton.config(state="disabled")
    elif numero < secreto:
        estado.set(f"El numero secreto es mayor. Quedan {intentos} intentos.")
    else:
        estado.set(f"El numero secreto es menor. Quedan {intentos} intentos.")

def reiniciar():
    global secreto, intentos
    secreto = random.randint(1, 20)
    intentos = 6
    estado.set("Tenes 6 intentos para adivinar.")
    entrada.delete(0, tk.END)
    boton.config(state="normal")

ventana = tk.Tk()
ventana.title("Adivina el numero")
ventana.geometry("420x310")
ventana.configure(bg=AZUL)

tk.Label(ventana, text="ADIVINA EL NUMERO", bg=AZUL, fg=CELESTE,
         font=("Arial", 20, "bold")).pack(pady=20)
tk.Label(ventana, text="Estoy pensando un numero del 1 al 20.",
         bg=AZUL, fg=BLANCO).pack()

entrada = tk.Entry(ventana, justify="center", font=("Arial", 16), width=12)
entrada.pack(pady=12)
entrada.bind("<Return>", lambda evento: comprobar())

boton = tk.Button(ventana, text="Comprobar", command=comprobar,
                  bg=TURQUESA, fg=AZUL, relief="flat", padx=18, pady=7)
boton.pack()

estado = tk.StringVar(value="Tenes 6 intentos para adivinar.")
tk.Label(ventana, textvariable=estado, bg=AZUL, fg=BLANCO,
         wraplength=370).pack(pady=18)
tk.Button(ventana, text="Nueva partida", command=reiniciar,
          bg=CELESTE, fg=AZUL, relief="flat", padx=15, pady=6).pack()

ventana.mainloop()
