# Consigna: sortear aleatoriamente el orden en que los estudiantes deben pasar a exponer.
import random

try:
    cantidad = int(input("Cantidad de alumnos: "))
    if cantidad <= 0:
        print("La cantidad debe ser positiva.")
    else:
        alumnos = []
        for i in range(cantidad):
            nombre = input(f"Nombre del alumno {i + 1}: ").strip()
            if nombre == "":
                nombre = f"Alumno {i + 1}"
            alumnos.append(nombre)

        random.shuffle(alumnos)
        print("\nOrden de exposicion:")
        for i, nombre in enumerate(alumnos, 1):
            print(f"{i}. {nombre}")
except ValueError:
    print("Ingrese una cantidad entera.")
