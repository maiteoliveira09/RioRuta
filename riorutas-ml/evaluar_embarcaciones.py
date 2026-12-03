import csv
from pathlib import Path
import numpy as np
import tensorflow as tf
import matplotlib.pyplot as plt
from PIL import Image, ImageOps
from sklearn.metrics import confusion_matrix, classification_report, accuracy_score

modelo = r"C:\Users\Administrador\AndroidStudioProjects\RioRutaAndroid\app\src\main\assets\model_unquant.tflite"
base = Path(r"C:\Users\Administrador\Documents\RioRuta\ml\teachable-machine\prueba")
destino = Path(r"C:\Users\Administrador\Documents\RioRuta\ml\teachable-machine\resultados")

clases = ["LANCHAS", "RÁPIDOS", "FERRY", "OTROS"]
carpetas = ["lancha", "rapido", "ferry", "otro"]
destino.mkdir(parents=True, exist_ok=True)

interpreter = tf.lite.Interpreter(model_path=modelo)
interpreter.allocate_tensors()
entrada = interpreter.get_input_details()[0]
salida = interpreter.get_output_details()[0]

reales, predichas, filas = [], [], []

for indice, carpeta in enumerate(carpetas):
    archivos = sorted(
        p for p in (base / carpeta).iterdir()
        if p.is_file() and p.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp"]
    )

    for archivo in archivos:
        imagen = Image.open(archivo).convert("RGB")
        imagen = ImageOps.fit(imagen, (224, 224), method=Image.Resampling.LANCZOS)
        datos = np.asarray(imagen, dtype=np.float32)
        datos = np.expand_dims((datos / 127.5) - 1.0, axis=0)

        interpreter.set_tensor(entrada["index"], datos)
        interpreter.invoke()
        probabilidades = interpreter.get_tensor(salida["index"])[0]

        prediccion = int(np.argmax(probabilidades))
        confianza = float(probabilidades[prediccion]) * 100

        reales.append(indice)
        predichas.append(prediccion)
        correcto = indice == prediccion

        filas.append([
            archivo.name, clases[indice], clases[prediccion],
            round(confianza, 2), "Sí" if correcto else "No"
        ])

        print(f"{archivo.name}: real={clases[indice]}, predicción={clases[prediccion]}, confianza={confianza:.2f}%, {'CORRECTO' if correcto else 'INCORRECTO'}")

if len(reales) != 40:
    raise SystemExit(f"\nSe encontraron {len(reales)} imágenes válidas, no 40. Revisa las carpetas.")

matriz = confusion_matrix(reales, predichas, labels=[0, 1, 2, 3])
precision = accuracy_score(reales, predichas) * 100

with open(destino / "resultados_40_fotografias.csv", "w", newline="", encoding="utf-8-sig") as f:
    escritor = csv.writer(f)
    escritor.writerow(["Fotografía", "Clase real", "Clase predicha", "Confianza (%)", "Correcto"])
    escritor.writerows(filas)

fig, ax = plt.subplots(figsize=(8, 6))
grafico = ax.imshow(matriz)
ax.set_xticks(range(4), clases, rotation=20)
ax.set_yticks(range(4), clases)
ax.set_xlabel("Clase predicha")
ax.set_ylabel("Clase real")
ax.set_title("Matriz de confusion - RioRutas")

for i in range(4):
    for j in range(4):
        ax.text(j, i, str(matriz[i, j]), ha="center", va="center")

fig.colorbar(grafico, ax=ax)
fig.tight_layout()
fig.savefig(destino / "matriz_confusion.png", dpi=200)
plt.close(fig)

informe = classification_report(
    reales, predichas, labels=[0, 1, 2, 3],
    target_names=clases, zero_division=0
)

texto = (
    f"Fotografías evaluadas: {len(reales)}\n"
    f"Aciertos: {sum(r == p for r, p in zip(reales, predichas))}\n"
    f"Precisión global: {precision:.2f}%\n\n"
    f"INFORME POR CLASE:\n{informe}\n"
    f"MATRIZ DE CONFUSIÓN:\n{matriz}\n"
)

(destino / "informe_evaluacion.txt").write_text(texto, encoding="utf-8")

print("\n========== EVALUACIÓN FINAL ==========")
print(texto)
print(f"Archivos guardados en: {destino}")
