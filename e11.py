# Consigna: procesar pedidos de varios productos, actualizar el stock y calcular las ventas del dia.

def procesar_inventario():
    productos = ["Monitor", "Teclado", "Mouse"]
    stock = [15, 8, 20]
    precios = [25000, 5000, 3500]
    ventas_totales = 0

    while True:
        print("\n--- SISTEMA DE DESPACHO DE ALMACEN ---")
        print("1. Realizar un pedido")
        print("2. Consultar stock")
        print("3. Ver ventas totales")
        print("4. Salir")

        opcion = input("Elija una opcion: ")

        if opcion == "1":
            print("\nProductos disponibles:")
            for i in range(len(productos)):
                print(i + 1, "-", productos[i], "| Precio: $", precios[i],
                      "| Stock:", stock[i])

            try:
                numero = int(input("Ingrese el numero del producto: "))
                if numero < 1 or numero > len(productos):
                    print("Opcion de producto incorrecta.")
                    continue

                indice = numero - 1
                cantidad = int(input("Ingrese la cantidad que desea comprar: "))

                if cantidad <= 0:
                    print("La cantidad debe ser mayor que cero.")
                elif cantidad <= stock[indice]:
                    total = cantidad * precios[indice]
                    stock[indice] -= cantidad
                    ventas_totales += total
                    print("Pedido procesado correctamente.")
                    print("Total a pagar: $", total)
                    print("Stock restante:", stock[indice])
                else:
                    print("Stock insuficiente. Disponible:", stock[indice])
            except ValueError:
                print("Debe ingresar un numero valido.")

        elif opcion == "2":
            print("\n--- STOCK DISPONIBLE ---")
            for i in range(len(productos)):
                print(productos[i], ":", stock[i], "unidades")

        elif opcion == "3":
            print("\nVentas totales del dia: $", ventas_totales)

        elif opcion == "4":
            print("Gracias por utilizar el sistema.")
            break

        else:
            print("Opcion incorrecta. Intente nuevamente.")


procesar_inventario()
