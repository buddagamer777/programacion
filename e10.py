# Consigna: convertir temperaturas en ambos sentidos.
print("1. Celsius a Fahrenheit"); print("2. Fahrenheit a Celsius")
op=input("Opcion: ")
try:
    t=float(input("Temperatura: "))
    if op=="1": print("Fahrenheit:",round(t*9/5+32,2))
    elif op=="2": print("Celsius:",round((t-32)*5/9,2))
    else: print("Opcion no valida.")
except ValueError: print("Ingrese una temperatura numerica.")
