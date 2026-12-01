# Consigna: invertir verticalmente una matriz, intercambiando sus filas.
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

arriba = 0
abajo = len(matriz) - 1

while arriba < abajo:
    auxiliar = matriz[arriba]
    matriz[arriba] = matriz[abajo]
    matriz[abajo] = auxiliar
    arriba += 1
    abajo -= 1

print("Matriz invertida verticalmente:")
for fila in matriz:
    print(fila)
