# Consigna: ingresar alumnos y mostrar el orden de exposicion al terminar.
try:
    n=int(input("Cantidad de alumnos: "))
    if n<=0: print("La cantidad debe ser positiva.")
    else:
        alumnos=[]
        for i in range(n):
            nombre=input(f"Nombre del alumno {i+1}: ").strip()
            alumnos.append(nombre if nombre else f"Alumno {i+1}")
        print("\nOrden de exposicion:")
        for i,nombre in enumerate(alumnos,1): print(f"{i}. {nombre}")
except ValueError: print("Ingrese un numero entero.")
