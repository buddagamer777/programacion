# Consigna: invertir horizontalmente cada fila de una matriz.
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for fila in matriz:
    izquierda = 0
    derecha = len(fila) - 1

    while izquierda < derecha:
        auxiliar = fila[izquierda]
        fila[izquierda] = fila[derecha]
        fila[derecha] = auxiliar
        izquierda += 1
        derecha -= 1

print("Matriz invertida horizontalmente:")
for fila in matriz:
    print(fila)
