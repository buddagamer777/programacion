# Consigna: calcular suma y producto de las diagonales de una matriz cuadrada.
try:
    n=int(input("Tamaño de la matriz: "))
    if n<=0: print("El tamaño debe ser positivo.")
    else:
        matriz=[]
        for i in range(n):
            fila=[]
            for j in range(n): fila.append(float(input(f"Elemento [{i}][{j}]: ")))
            matriz.append(fila)
        sp=ss=0; pp=ps=1
        for i in range(n):
            sp+=matriz[i][i]; pp*=matriz[i][i]
            ss+=matriz[i][n-1-i]; ps*=matriz[i][n-1-i]
        print("Suma diagonal principal:",sp); print("Producto diagonal principal:",pp)
        print("Suma diagonal secundaria:",ss); print("Producto diagonal secundaria:",ps)
except ValueError: print("Ingrese valores numericos.")
