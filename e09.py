# Consigna: pedir un entero positivo y calcular su factorial.
try:
    n=int(input("Ingrese un entero positivo: "))
    if n<=0: print("El numero debe ser mayor que cero.")
    else:
        factorial=1
        for i in range(1,n+1): factorial*=i
        print("Factorial:",factorial)
except ValueError: print("Debe ingresar un numero entero.")
