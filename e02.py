# Consigna: generar un numero aleatorio entre 2 y 20 y adivinarlo en 6 intentos.
import random

secreto = random.randint(2, 20)
intentos = 6

print("Tenes 6 intentos para adivinar un numero del 2 al 20.")

for i in range(1, intentos + 1):
    try:
        numero = int(input(f"Intento {i}: "))
        if numero < 2 or numero > 20:
            print("Ingresa un numero entre 2 y 20.")
            continue
    except ValueError:
        print("Tenes que ingresar un numero entero.")
        continue

    if numero < secreto:
        print("El numero secreto es mayor.")
    elif numero > secreto:
        print("El numero secreto es menor.")
    else:
        print("Ganaste! Adivinaste el numero.")
        break
else:
    print("Te quedaste sin intentos. El numero era:", secreto)
