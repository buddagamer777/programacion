# Consigna: calcular el promedio de notas de los estudiantes.
try:
    cantidad=int(input("Cantidad de estudiantes: "))
    if cantidad<=0: print("La cantidad debe ser mayor que cero.")
    else:
        suma=0
        for i in range(cantidad): suma+=float(input(f"Nota del estudiante {i+1}: "))
        print("Promedio:",round(suma/cantidad,2))
except ValueError: print("Ingrese cantidades y notas numericas validas.")
