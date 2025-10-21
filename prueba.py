import numpy as np
import pandas as pd

# Datos de prueba
data = np.array([
    [85, 78, 90, 88, 95],
    [60, 65, 70, 75, 80],
])

df = pd.DataFrame(data, columns=["Matemáticas", "Ciencias", "Lenguaje", "Inglés", "Asistencia(%)"])

print("Promedio por materia:")
print(df.mean())