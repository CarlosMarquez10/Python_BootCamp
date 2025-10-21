# Se importa la librería pandas, comúnmente con el alias 'pd'.
# Es la herramienta principal en Python para el análisis y manipulación de datos.
import pandas as pd

# Se definen los datos de la tabla en un diccionario de Python.
# Cada clave del diccionario corresponde a una columna ('Mes', 'Ventas', 'Gastos').
# El valor asociado a cada clave es una lista con los datos de esa columna.
datos_tabla = {
    'Mes': ['Enero', 'Febrero', 'Marzo', 'Abril'],
    'Ventas': [30500, 35600, 28300, 33900],
    'Gastos': [22000, 23400, 18100, 20700]
}

# Se crea el DataFrame utilizando la función DataFrame() de pandas,
# pasándole el diccionario como argumento.
# Pandas organiza automáticamente los datos en una estructura de tabla.
df = pd.DataFrame(datos_tabla)

# Se imprime el DataFrame en la consola para mostrar el resultado.
# La salida será una tabla bien formateada con los datos proporcionados.
print("--- DataFrame generado a partir de la tabla ---")
print(df)
