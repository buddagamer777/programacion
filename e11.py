# Consigna: procesar un pedido y actualizar el stock sin recursividad.
def procesar_inventario(stock,cantidad):
    if cantidad<=0: print("La cantidad pedida debe ser positiva.")
    elif stock>=cantidad:
        stock-=cantidad
        print("Pedido realizado. Stock restante:",stock)
    else: print("Stock insuficiente. Disponible:",stock)
try:
    stock=int(input("Stock actual: ")); pedido=int(input("Cantidad pedida: "))
    if stock<0: print("El stock no puede ser negativo.")
    else: procesar_inventario(stock,pedido)
except ValueError: print("Ingrese cantidades enteras.")
