import json
import random
from pathlib import Path

import joblib
import keras
import numpy as np
import pandas as pd
import tensorflow as tf

from sklearn.compose import ColumnTransformer
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler

SEMILLA = 42
random.seed(SEMILLA)
np.random.seed(SEMILLA)
tf.random.set_seed(SEMILLA)

BASE = Path(__file__).resolve().parent
CSV = BASE / "viajes.csv"
SALIDA = BASE.parent / "riorutas-ml" / "prediccion" / "modelos"
SALIDA.mkdir(parents=True, exist_ok=True)

print("Leyendo datos...")
df = pd.read_csv(CSV)

columnas = [
    "origen", "destino", "tipo_embarcacion",
    "sentido", "temporada", "distancia_km",
    "duracion_horas"
]

df = df[columnas].dropna().copy()
for campo in ["origen", "destino", "tipo_embarcacion", "sentido", "temporada"]:
    df[campo] = df[campo].astype(str).str.strip().str.lower()

df["distancia_km"] = pd.to_numeric(df["distancia_km"], errors="coerce")
df["duracion_horas"] = pd.to_numeric(df["duracion_horas"], errors="coerce")
df = df.dropna()

if len(df) < 30:
    raise ValueError("No hay suficientes registros para entrenar.")

categoricas = [
    "origen", "destino", "tipo_embarcacion", "sentido", "temporada"
]
numericas = ["distancia_km"]

X = df[categoricas + numericas]
y = df["duracion_horas"].to_numpy(dtype=np.float32)

print("Registros válidos:", len(df))

X_ent, X_prueba, y_ent, y_prueba = train_test_split(
    X, y, test_size=0.20, random_state=SEMILLA
)

X_train, X_val, y_train, y_val = train_test_split(
    X_ent, y_ent, test_size=0.20, random_state=SEMILLA
)

preprocesador = ColumnTransformer([
    ("categorias", OneHotEncoder(
        handle_unknown="ignore", sparse_output=False
    ), categoricas),
    ("numericas", StandardScaler(), numericas),
])

X_train_p = preprocesador.fit_transform(X_train).astype(np.float32)
X_val_p = preprocesador.transform(X_val).astype(np.float32)
X_prueba_p = preprocesador.transform(X_prueba).astype(np.float32)

modelo = keras.Sequential([
    keras.layers.Input(shape=(X_train_p.shape[1],)),
    keras.layers.Dense(64, activation="relu"),
    keras.layers.Dense(32, activation="relu"),
    keras.layers.Dense(1, activation="softplus"),
])

modelo.compile(
    optimizer=keras.optimizers.Adam(learning_rate=0.001),
    loss="mse",
    metrics=["mae"],
)

parada = keras.callbacks.EarlyStopping(
    monitor="val_loss",
    patience=25,
    restore_best_weights=True,
)

print("Entrenando red neuronal...")
modelo.fit(
    X_train_p,
    y_train,
    validation_data=(X_val_p, y_val),
    epochs=250,
    batch_size=16,
    callbacks=[parada],
    verbose=1,
)

predicciones = modelo.predict(X_prueba_p, verbose=0).reshape(-1)
mae = float(mean_absolute_error(y_prueba, predicciones))
mae_base = float(mean_absolute_error(
    y_prueba, np.full(len(y_prueba), y_train.mean())
))

rutas = sorted(
    df[["origen", "destino"]]
    .drop_duplicates()
    .values.tolist()
)

combinaciones = sorted(
    df[["origen", "destino", "tipo_embarcacion"]]
    .drop_duplicates()
    .to_dict(orient="records"),
    key=lambda x: (x["origen"], x["destino"], x["tipo_embarcacion"])
)

modelo.save(SALIDA / "modelo_tiempo.keras")
joblib.dump(preprocesador, SALIDA / "preprocesador.joblib")

metadata = {
    "version": "1.0",
    "mae_test": round(mae, 4),
    "mae_base": round(mae_base, 4),
    "filas": int(len(df)),
    "filas_prueba": int(len(y_prueba)),
    "rutas_entrenamiento": rutas,
    "combinaciones_entrenamiento": combinaciones,
    "origen_datos": "Datos sintéticos de demostración; no son viajes reales."
}

(SALIDA / "metadata.json").write_text(
    json.dumps(metadata, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

print("\n===== ENTRENAMIENTO FINALIZADO =====")
print("MAE del modelo:", round(mae, 4), "horas")
print("MAE de referencia:", round(mae_base, 4), "horas")
print("Mejora frente a referencia:", mae < mae_base)
print("Combinaciones:", len(combinaciones))
print("Archivos guardados en:", SALIDA)
for nombre in [
    "modelo_tiempo.keras",
    "preprocesador.joblib",
    "metadata.json"
]:
    print("-", nombre)
print("IMPORTANTE: modelo entrenado con datos sintéticos de demostración.")
