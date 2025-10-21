import pandas as pd

def alumnos_aprobados(diccionario_notas):
    """
    Recibe un diccionario con las notas de los alumnos y
    devuelve una serie con los alumnos aprobados (nota >= 3.0)
    ordenada de mayor a menor.
    """
    # Convertir el diccionario en una serie
    notas = pd.Series(diccionario_notas)
    
    # Filtrar aprobados (nota >= 3.0)
    aprobados = notas[notas >= 3.0]
    
    # Ordenar de mayor a menor
    aprobados_ordenados = aprobados.sort_values(ascending=False)
    
    return aprobados_ordenados


# === Ejemplo de uso ===
if __name__ == "__main__":
    notas_alumnos = {
        'Ana': 4.5,
        'Luis': 2.8,
        'María': 4.9,
        'Carlos': 2.7,
        'Laura': 4.2,
        'José': 3.0
    }

    resultado = alumnos_aprobados(notas_alumnos)
    
    print("🎓 Alumnos aprobados (de mayor a menor):")
    print(resultado)
