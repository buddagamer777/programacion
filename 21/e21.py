# Trabajo 21 - Conversor de unidades
# Permite convertir diferentes unidades usando una ventana grafica.

import tkinter as tk
from tkinter import ttk, messagebox


def actualizar_conversiones(*args):
    categoria = variable_categoria.get()

    opciones = {
        "Longitud": ["Metros a kilometros", "Metros a millas", "Centimetros a pulgadas", "Metros a pies"],
        "Temperatura": ["Celsius a Fahrenheit", "Celsius a Kelvin", "Fahrenheit a Kelvin"],
        "Masa": ["Kilogramos a libras", "Gramos a onzas", "Toneladas a kilogramos"],
        "Velocidad": ["Km/h a mph", "Km/h a m/s", "Km/h a nudos"],
        "Volumen": ["Litros a galones", "Litros a pies cubicos"],
        "Monedas": ["Pesos a dolares", "Pesos a reales", "Pesos a euros"],
        "Informatica": ["Bytes a KB", "KB a MB", "MB a GB"]
    }

    combo_conversion["values"] = opciones.get(categoria, [])
    if opciones.get(categoria):
        combo_conversion.current(0)


def convertir():
    try:
        valor = float(entrada_valor.get())
        categoria = variable_categoria.get()
        conversion = combo_conversion.get()

        if categoria == "Longitud":
            if conversion == "Metros a kilometros":
                resultado = valor / 1000
            elif conversion == "Metros a millas":
                resultado = valor / 1609.34
            elif conversion == "Centimetros a pulgadas":
                resultado = valor / 2.54
            else:
                resultado = valor * 3.28084

        elif categoria == "Temperatura":
            if conversion == "Celsius a Fahrenheit":
                resultado = (valor * 9 / 5) + 32
            elif conversion == "Celsius a Kelvin":
                resultado = valor + 273.15
            else:
                resultado = (valor - 32) * 5 / 9 + 273.15

        elif categoria == "Masa":
            if conversion == "Kilogramos a libras":
                resultado = valor * 2.20462
            elif conversion == "Gramos a onzas":
                resultado = valor / 28.3495
            else:
                resultado = valor * 1000

        elif categoria == "Velocidad":
            if conversion == "Km/h a mph":
                resultado = valor / 1.60934
            elif conversion == "Km/h a m/s":
                resultado = valor / 3.6
            else:
                resultado = valor / 1.852

        elif categoria == "Volumen":
            if conversion == "Litros a galones":
                resultado = valor / 3.78541
            else:
                resultado = valor / 28.3168

        elif categoria == "Monedas":
            # Valores de ejemplo, no son cotizaciones en tiempo real.
            if conversion == "Pesos a dolares":
                resultado = valor / 1000
            elif conversion == "Pesos a reales":
                resultado = valor / 200
            else:
                resultado = valor / 1100

        elif categoria == "Informatica":
            if conversion == "Bytes a KB":
                resultado = valor / 1024
            elif conversion == "KB a MB":
                resultado = valor / 1024
            else:
                resultado = valor / 1024

        etiqueta_resultado.config(text=f"Resultado: {resultado:.4f}")

    except ValueError:
        messagebox.showerror("Error", "Ingresa un numero valido.")
    except Exception:
        messagebox.showerror("Error", "Selecciona una categoria y una conversion.")


# Ventana principal
app = tk.Tk()
app.title("Conversor de unidades")
app.geometry("430x440")
app.resizable(False, False)
app.configure(bg="#102A43")

# Titulo
titulo = tk.Label(
    app, text="CONVERSOR DE UNIDADES",
    font=("Arial", 17, "bold"), bg="#102A43", fg="#38BDF8"
)
titulo.pack(pady=20)

# Categoria
tk.Label(app, text="Selecciona una categoria:", font=("Arial", 11),
         bg="#102A43", fg="white").pack(pady=5)

variable_categoria = tk.StringVar(value="Longitud")
combo_categoria = ttk.Combobox(
    app, textvariable=variable_categoria,
    values=["Longitud", "Temperatura", "Masa", "Velocidad",
            "Volumen", "Monedas", "Informatica"],
    state="readonly", width=28
)
combo_categoria.pack(pady=5)

# Tipo de conversion
tk.Label(app, text="Tipo de conversion:", font=("Arial", 11),
         bg="#102A43", fg="white").pack(pady=5)

combo_conversion = ttk.Combobox(app, state="readonly", width=28)
combo_conversion.pack(pady=5)

# Valor a convertir
tk.Label(app, text="Ingresa el valor:", font=("Arial", 11),
         bg="#102A43", fg="white").pack(pady=5)

entrada_valor = tk.Entry(app, font=("Arial", 12), justify="center", width=22)
entrada_valor.pack(pady=8)

# Boton para realizar la conversion
boton_convertir = tk.Button(
    app, text="CONVERTIR", command=convertir,
    font=("Arial", 11, "bold"), bg="#2DD4BF",
    fg="#102A43", activebackground="#38BDF8",
    relief="flat", width=18, height=2
)
boton_convertir.pack(pady=18)

# Resultado
etiqueta_resultado = tk.Label(
    app, text="Resultado: ",
    font=("Arial", 13, "bold"), bg="#102A43", fg="white"
)
etiqueta_resultado.pack(pady=10)

variable_categoria.trace_add("write", actualizar_conversiones)
actualizar_conversiones()

app.mainloop()

