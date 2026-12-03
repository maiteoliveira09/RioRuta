import csv
import random
from pathlib import Path
from itertools import product

random.seed(42)

carpeta = Path(__file__).parent
archivo = carpeta / "viajes.csv"

# Distancias ilustrativas para pruebas académicas.
rutas = {
    "nauta": 100,
    "requena": 157,
    "contamana": 450,
    "yurimaguas": 620,
    "santa rosa": 325,
}

velocidades = {
    "lancha": 14,
    "rapido": 28,
    "ferry": 12,
}

factores_sentido = {
    "surcada": 1.12,
    "bajada": 0.88,
}

factores_temporada = {
    "creciente": 1.08,
    "vaciante": 0.94,
}

combinaciones = []

for destino, distancia in rutas.items():
    for origen, destino_final in [
        ("iquitos", destino),
        (destino, "iquitos"),
    ]:
        for tipo, sentido, temporada in product(
            velocidades, factores_sentido, factores_temporada
        ):
            combinaciones.append(
                (origen, destino_final, tipo, sentido, temporada, distancia)
            )

columnas = [
    "origen",
    "destino",
    "tipo_embarcacion",
    "sentido",
    "temporada",
    "distancia_km",
    "duracion_horas",
]

registros = []

for i in range(300):
    origen, destino, tipo, sentido, temporada, distancia = (
        combinaciones[i % len(combinaciones)]
    )

    distancia_real = distancia * random.uniform(0.98, 1.02)

    velocidad = (
        velocidades[tipo]
        * factores_sentido[sentido]
        * factores_temporada[temporada]
    )

    duracion = distancia_real / velocidad
    duracion *= random.uniform(0.94, 1.06)

    registros.append({
        "origen": origen,
        "destino": destino,
        "tipo_embarcacion": tipo,
        "sentido": sentido,
        "temporada": temporada,
        "distancia_km": round(distancia_real, 2),
        "duracion_horas": round(duracion, 2),
    })

with archivo.open("w", newline="", encoding="utf-8-sig") as f:
    escritor = csv.DictWriter(f, fieldnames=columnas)
    escritor.writeheader()
    escritor.writerows(registros)

print("CSV DE DEMOSTRACION CREADO")
print("Archivo:", archivo)
print("Registros:", len(registros))
print("Columnas:", ", ".join(columnas))
print("IMPORTANTE: son datos sintéticos, no viajes reales.")
