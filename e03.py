# Consigna: convertir entre decimal, binario y hexadecimal y mostrar ASCII.
numero=input("Numero: ").strip()
origen=input("Sistema de origen (decimal/binario/hexadecimal): ").lower().strip()
destino=input("Sistema de destino (decimal/binario/hexadecimal): ").lower().strip()
bases={"decimal":10,"binario":2,"hexadecimal":16}
try:
    if origen not in bases or destino not in bases: raise ValueError
    valor=int(numero,bases[origen])
    if valor<0: raise ValueError
    resultado=str(valor) if destino=="decimal" else bin(valor)[2:] if destino=="binario" else hex(valor)[2:].upper()
    print("Resultado:",resultado)
    print("Caracter ASCII:",chr(valor) if valor<=127 else "Fuera del ASCII estandar")
except ValueError:
    print("Numero o sistema no valido.")
