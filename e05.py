# Consigna: repartir caramelos entre estudiantes e indicar cuantos recibe cada uno y cuantos sobran.
try:
    caramelos = int(input("Cantidad de caramelos: "))
    estudiantes = int(input("Cantidad de estudiantes: "))

    if caramelos < 0:
        print("La cantidad de caramelos no puede ser negativa.")
    elif estudiantes <= 0:
        print("Tiene que haber al menos un estudiante.")
    else:
        por_estudiante = caramelos // estudiantes
        sobrantes = caramelos % estudiantes
        print("Caramelos para cada estudiante:", por_estudiante)
        print("Caramelos que sobran:", sobrantes)
except ValueError:
    print("Ingrese cantidades enteras.")
