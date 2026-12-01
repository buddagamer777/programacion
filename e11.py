# Consigna: procesar pedidos de varios productos, actualizar el stock y calcular las ventas del dia.
def procesar_inventario():
    productos = ["Monitor", "Teclado", "Mouse"]
    stock = [15, 8, 20]
    precios = [25000, 5000, 3500]
    pedidos = [10, 12, 5]
    ventas_totales = 0

    print("--- Sistema de despacho de almacen ---")
    for i in range(len(productos)):
        nombre = productos[i]
        cantidad = pedidos[i]
        print("\nProducto:", nombre)
        print("Cantidad pedida:", cantidad)

        if stock[i] >= cantidad:
            total = cantidad * precios[i]
            ventas_totales += total
            stock[i] -= cantidad
            print("Pedido procesado.")
            print("Stock restante:", stock[i])
            print("Total del pedido: $", total)
        else:
            print("Stock insuficiente. Stock disponible:", stock[i])

    print("\n--- Resumen del dia ---")
    print("Ventas totales: $", ventas_totales)
    print("Stock final:", stock)

procesar_inventario()
