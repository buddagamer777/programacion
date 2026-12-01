# Consigna: cifrar un mensaje mediante el metodo Cesar.
def cesar(texto,desplazamiento):
    salida=""
    for c in texto:
        if "a"<=c<="z": salida+=chr((ord(c)-97+desplazamiento)%26+97)
        elif "A"<=c<="Z": salida+=chr((ord(c)-65+desplazamiento)%26+65)
        else: salida+=c
    return salida
mensaje=input("Mensaje: ")
try:
    clave=int(input("Desplazamiento: "))
    print("Mensaje cifrado:",cesar(mensaje,clave))
except ValueError: print("El desplazamiento debe ser entero.")
