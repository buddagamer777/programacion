# Consigna: calcular edad en años, meses y dias, dias vividos y timestamp.
from datetime import date,datetime
try:
    d=int(input("Dia de nacimiento: ")); m=int(input("Mes: ")); a=int(input("Anio: "))
    nacimiento=date(a,m,d); hoy=date.today()
    if nacimiento>hoy: print("La fecha no puede estar en el futuro.")
    else:
        dias_totales=(hoy-nacimiento).days
        anios=hoy.year-a; meses=hoy.month-m; dias=hoy.day-d
        if dias<0:
            meses-=1
            mes_ant=12 if hoy.month==1 else hoy.month-1
            anio_ant=hoy.year-1 if hoy.month==1 else hoy.year
            dias+=(date(hoy.year,hoy.month,1)-date(anio_ant,mes_ant,1)).days
        if meses<0: anios-=1; meses+=12
        print(f"Edad: {anios} años, {meses} meses y {dias} dias.")
        print("Dias vividos:",dias_totales)
        print("Timestamp:",int(datetime(a,m,d).timestamp()))
except ValueError: print("La fecha ingresada no es valida.")
