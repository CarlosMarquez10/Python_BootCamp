import pandas as pd

# Pedir al usuario el rango de años
inicio = int(input("Ingrese el año inicial: "))
fin = int(input("Ingrese el año final: "))

# Crear un diccionario para guardar las ventas
ventas = {}

# Pedir las ventas año por año
for año in range(inicio, fin + 1):
    venta = float(input(f"Ingrese las ventas del año {año}: "))
    ventas[año] = venta

# Crear una Serie de pandas indexada por los años
serie_ventas = pd.Series(ventas)

# Calcular el descuento del 10%
serie_descuento = serie_ventas * 0.9  # (resta el 10%)

# Mostrar resultados
print("\n📊 Ventas originales:")
print(serie_ventas)

print("\n💸 Ventas con 10% de descuento:")
print(serie_descuento.round(2))
