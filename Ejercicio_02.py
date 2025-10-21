import pandas as pd
import numpy as np

def resumen_notas(diccionario_notas):
    """
    Recibe un diccionario con las notas de los alumnos
    y devuelve una serie con la nota mínima, máxima, media y desviación típica.
    """
    notas = pd.Series(diccionario_notas)
    
    resumen = pd.Series({
        'Nota mínima': notas.min(),
        'Nota máxima': notas.max(),
        'Media': notas.mean(),
        'Desviación típica': notas.std()
    })
    
    # Redondear a 2 decimales
    resumen = resumen.round(2)
    
    return resumen


# === Ejemplo de uso ===
if __name__ == "__main__":
    notas_alumnos = {
        'Ana': 4.5,
        'Luis': 3.8,
        'María': 4.9,
        'Carlos': 2.7,
        'Laura': 4.2,
        'José': 3.0
    }
    

    """Llamar a la función y mostrar el resultado"""
    
    resultado = resumen_notas(notas_alumnos)
    print("📊 Resumen de notas:")
    print(resultado)
