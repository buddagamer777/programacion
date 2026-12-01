# Consigna: realizar operaciones basicas con dos numeros.
try:
    a=float(input("Primer numero: ")); b=float(input("Segundo numero: "))
    op=input("Operacion (+, -, *, /): ")
    if op=="+": r=a+b
    elif op=="-": r=a-b
    elif op=="*": r=a*b
    elif op=="/" and b!=0: r=a/b
    elif op=="/": r=None; print("No se puede dividir por cero.")
    else: r=None; print("Operacion no valida.")
    if r is not None: print("Resultado:",r)
except ValueError: print("Ingrese numeros validos.")
