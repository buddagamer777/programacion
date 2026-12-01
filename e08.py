# Consigna: calcular el area de un circulo y el volumen de un cilindro con una funcion.
import math
def area_circulo(radio): return math.pi*radio**2
try:
    r=float(input("Radio: "))
    if r<=0: print("El radio debe ser positivo.")
    else:
        print("Area del circulo:",round(area_circulo(r),2))
        h=float(input("Altura del cilindro: "))
        if h<=0: print("La altura debe ser positiva.")
        else: print("Volumen del cilindro:",round(area_circulo(r)*h,2))
except ValueError: print("Ingrese valores numericos.")
