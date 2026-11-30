import tkinter as tk
from tkinter import messagebox


# ==========================================
# ALFABETO ESPAÑOL
# ==========================================

ALFABETO = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"


# ==========================================
# CIFRAR
# ==========================================

def cifrar(mensaje, clave):

    resultado = ""
    clave = clave.upper()
    posicion_clave = 0

    for letra in mensaje.upper():

        if letra in ALFABETO:

            posicion_mensaje = ALFABETO.index(letra)

            posicion_clave_actual = ALFABETO.index(
                clave[posicion_clave % len(clave)]
            )

            nueva_posicion = (
                posicion_mensaje + posicion_clave_actual
            ) % len(ALFABETO)

            resultado += ALFABETO[nueva_posicion]

            posicion_clave += 1

        else:
            resultado += letra

    return resultado


# ==========================================
# DESCIFRAR
# ==========================================

def descifrar(mensaje, clave):

    resultado = ""
    clave = clave.upper()
    posicion_clave = 0

    for letra in mensaje.upper():

        if letra in ALFABETO:

            posicion_mensaje = ALFABETO.index(letra)

            posicion_clave_actual = ALFABETO.index(
                clave[posicion_clave % len(clave)]
            )

            nueva_posicion = (
                posicion_mensaje - posicion_clave_actual
            ) % len(ALFABETO)

            resultado += ALFABETO[nueva_posicion]

            posicion_clave += 1

        else:
            resultado += letra

    return resultado


# ==========================================
# VERIFICAR CLAVE
# ==========================================

def clave_valida(clave):

    for letra in clave.upper():

        if letra not in ALFABETO:
            return False

    return True


# ==========================================
# BOTÓN CIFRAR
# ==========================================

def cifrar_mensaje():

    mensaje = entrada_mensaje.get("1.0", tk.END).strip()
    clave = entrada_clave.get().strip()

    if mensaje == "":
        messagebox.showwarning(
            "Aviso",
            "Escribe un mensaje primero."
        )
        return

    if clave == "":
        messagebox.showwarning(
            "Aviso",
            "Escribe una clave."
        )
        return

    if not clave_valida(clave):
        messagebox.showerror(
            "Error",
            "La clave solo puede contener letras."
        )
        return

    resultado = cifrar(mensaje, clave)

    salida.delete("1.0", tk.END)
    salida.insert(tk.END, resultado)


# ==========================================
# BOTÓN DESCIFRAR
# ==========================================

def descifrar_mensaje():

    mensaje = entrada_mensaje.get("1.0", tk.END).strip()
    clave = entrada_clave.get().strip()

    if mensaje == "":
        messagebox.showwarning(
            "Aviso",
            "Escribe un mensaje primero."
        )
        return

    if clave == "":
        messagebox.showwarning(
            "Aviso",
            "Escribe una clave."
        )
        return

    if not clave_valida(clave):
        messagebox.showerror(
            "Error",
            "La clave solo puede contener letras."
        )
        return

    resultado = descifrar(mensaje, clave)

    salida.delete("1.0", tk.END)
    salida.insert(tk.END, resultado)


# ==========================================
# LIMPIAR
# ==========================================

def limpiar():

    entrada_mensaje.delete("1.0", tk.END)
    entrada_clave.delete(0, tk.END)
    salida.delete("1.0", tk.END)


# ==========================================
# VENTANA PRINCIPAL
# ==========================================

ventana = tk.Tk()

ventana.title("Cifrado Vigenère")

ventana.geometry("650x620")

ventana.resizable(False, False)


# ==========================================
# COLORES
# ==========================================

FONDO = "#E9D5FF"
MORADO = "#7B2CBF"
MORADO_OSCURO = "#4C1D95"
MORADO_MEDIO = "#8B5CF6"
LILA = "#C084FC"
BLANCO = "#FFFFFF"
TEXTO = "#3B0764"


ventana.configure(bg=FONDO)


# ==========================================
# DECORACIÓN SUPERIOR
# ==========================================

decoracion = tk.Label(
    ventana,
    text="✦  ✧  ♥  ✧  ✦  ✧  ♥  ✧  ✦",
    font=("Arial", 15),
    bg=FONDO,
    fg=MORADO
)

decoracion.pack(pady=(10, 0))


# ==========================================
# TÍTULO
# ==========================================

titulo = tk.Label(
    ventana,
    text="🔐 CIFRADO VIGENÈRE",
    font=("Arial", 24, "bold"),
    bg=FONDO,
    fg=MORADO_OSCURO
)

titulo.pack(pady=5)


subtitulo = tk.Label(
    ventana,
    text="✦ Protege tus mensajes con una clave ✦",
    font=("Arial", 11, "italic"),
    bg=FONDO,
    fg=MORADO
)

subtitulo.pack(pady=(0, 15))


# ==========================================
# MARCO PRINCIPAL
# ==========================================

marco = tk.Frame(
    ventana,
    bg=BLANCO,
    bd=3,
    relief="ridge"
)

marco.pack(
    padx=35,
    pady=5,
    fill="both"
)


# ==========================================
# MENSAJE
# ==========================================

tk.Label(
    marco,
    text="♥  MENSAJE",
    font=("Arial", 12, "bold"),
    bg=BLANCO,
    fg=MORADO_OSCURO
).pack(pady=(15, 5))


entrada_mensaje = tk.Text(
    marco,
    width=58,
    height=6,
    font=("Arial", 11),
    bg="#FAF5FF",
    fg=TEXTO,
    insertbackground=MORADO,
    relief="solid",
    bd=1
)

entrada_mensaje.pack(pady=5)


# ==========================================
# CLAVE
# ==========================================

tk.Label(
    marco,
    text="✦  CLAVE SECRETA",
    font=("Arial", 12, "bold"),
    bg=BLANCO,
    fg=MORADO_OSCURO
).pack(pady=(12, 5))


entrada_clave = tk.Entry(
    marco,
    width=30,
    font=("Arial", 11),
    justify="center",
    bg="#FAF5FF",
    fg=TEXTO,
    insertbackground=MORADO,
    relief="solid",
    bd=1
)

entrada_clave.pack(pady=5)


# ==========================================
# BOTONES
# ==========================================

frame_botones = tk.Frame(
    marco,
    bg=BLANCO
)

frame_botones.pack(pady=18)


boton_cifrar = tk.Button(
    frame_botones,
    text="🔒  CIFRAR",
    width=15,
    command=cifrar_mensaje,
    bg=MORADO,
    fg=BLANCO,
    activebackground=MORADO_OSCURO,
    activeforeground=BLANCO,
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2"
)

boton_cifrar.grid(
    row=0,
    column=0,
    padx=5
)


boton_descifrar = tk.Button(
    frame_botones,
    text="🔓  DESCIFRAR",
    width=15,
    command=descifrar_mensaje,
    bg=MORADO_MEDIO,
    fg=BLANCO,
    activebackground=MORADO,
    activeforeground=BLANCO,
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2"
)

boton_descifrar.grid(
    row=0,
    column=1,
    padx=5
)


boton_limpiar = tk.Button(
    frame_botones,
    text="✦  LIMPIAR",
    width=15,
    command=limpiar,
    bg=MORADO_OSCURO,
    fg=BLANCO,
    activebackground=MORADO,
    activeforeground=BLANCO,
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2"
)

boton_limpiar.grid(
    row=0,
    column=2,
    padx=5
)


# ==========================================
# RESULTADO
# ==========================================

tk.Label(
    marco,
    text="✧  RESULTADO  ✧",
    font=("Arial", 12, "bold"),
    bg=BLANCO,
    fg=MORADO_OSCURO
).pack(pady=(5, 5))


salida = tk.Text(
    marco,
    width=58,
    height=6,
    font=("Arial", 11),
    bg="#FAF5FF",
    fg=TEXTO,
    relief="solid",
    bd=1
)

salida.pack(pady=(5, 15))


# ==========================================
# DECORACIÓN INFERIOR
# ==========================================

pie = tk.Label(
    ventana,
    text="♥  ✦  Mensajes seguros  ✦  ♥",
    font=("Arial", 11, "italic"),
    bg=FONDO,
    fg=MORADO_OSCURO
)

pie.pack(pady=12)


# ==========================================
# INICIAR
# ==========================================

ventana.mainloop()