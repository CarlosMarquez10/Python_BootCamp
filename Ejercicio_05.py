# Se importan las librerías pandas y numpy.
# pandas para la manipulación de datos y numpy para cálculos numéricos.
import pandas as pd
import numpy as np

def calcular_balance(df, meses):
    """
    Calcula el balance total (ventas - gastos) para una lista de meses.

    Args:
        df (pd.DataFrame): El DataFrame con las columnas 'Mes', 'Ventas' y 'Gastos'.
        meses (list): Una lista de strings con los nombres de los meses a considerar.

    Returns:
        float: El balance total para los meses seleccionados.
    """
    # Se filtra el DataFrame para obtener solo las filas de los meses especificados.
    df_filtrado = df[df['Mes'].isin(meses)]

    # Se convierten las columnas de Ventas y Gastos a arrays de NumPy.
    ventas = df_filtrado['Ventas'].to_numpy()
    gastos = df_filtrado['Gastos'].to_numpy()

    # Se calcula la diferencia entre ventas y gastos.
    balances = ventas - gastos

    # Se suman todos los balances individuales para obtener el total.
    balance_total = np.sum(balances)

    return balance_total

# --- Datos iniciales (Ejercicio 4) ---
# Se definen los datos de la tabla en un diccionario.
datos_tabla = {
    'Mes': ['Enero', 'Febrero', 'Marzo', 'Abril'],
    'Ventas': [30500, 35600, 28300, 33900],
    'Gastos': [22000, 23400, 18100, 20700]
}

# Se crea el DataFrame a partir del diccionario.
df = pd.DataFrame(datos_tabla)

# Se imprime el DataFrame original.
print("--- DataFrame generado a partir de la tabla ---")
print(df)
print("\n" + "="*40 + "\n") # Separador visual

# --- Cálculo del balance (Ejercicio 5) ---
# Se define una lista de meses para probar la función.
meses_a_calcular = ['Enero', 'Marzo']
balance_calculado = calcular_balance(df, meses_a_calcular)

# Se imprime el resultado.
print(f"--- Cálculo del balance para los meses seleccionados ---")
print(f"Meses seleccionados: {meses_a_calcular}")
print(f"El balance total es: {balance_calculado}")

# --- Otro ejemplo de cálculo ---
meses_a_calcular_2 = ['Febrero', 'Abril']
balance_calculado_2 = calcular_balance(df, meses_a_calcular_2)
print(f"\nMeses seleccionados: {meses_a_calcular_2}")
print(f"El balance total es: {balance_calculado_2}")