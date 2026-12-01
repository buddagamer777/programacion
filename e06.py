# Consigna: simular un cajero que entrega billetes de $1000 y $200.
# Informar cuantos billetes entrega y cuanto dinero no se pudo extraer.
try:
    monto = int(input("Cantidad que desea extraer: "))
    billetes_1000 = int(input("Cantidad disponible de billetes de $1000: "))
    billetes_200 = int(input("Cantidad disponible de billetes de $200: "))

    if monto < 0 or billetes_1000 < 0 or billetes_200 < 0:
        print("Los valores no pueden ser negativos.")
    else:
        usados_1000 = min(monto // 1000, billetes_1000)
        restante = monto - usados_1000 * 1000

        usados_200 = min(restante // 200, billetes_200)
        restante -= usados_200 * 200

        print("Billetes de $1000 entregados:", usados_1000)
        print("Billetes de $200 entregados:", usados_200)
        print("Saldo que no se pudo extraer:", restante)
except ValueError:
    print("Ingrese cantidades enteras.")
