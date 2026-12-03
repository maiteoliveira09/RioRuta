# RÍORUTAS – Clasificador de embarcaciones

## Descripción
Sistema de clasificación de embarcaciones mediante inteligencia artificial.

## Tecnologías
- React y Vite
- Teachable Machine
- TensorFlow.js
- Android Studio y Kotlin
- TensorFlow Lite
- Python y Django REST Framework
- SQLite

## Categorías
- LANCHAS
- RÁPIDOS
- FERRY
- OTROS

## Evaluación
Se evaluaron 40 fotografías, 10 por categoría.

- Aciertos: 26
- Errores: 14
- Precisión global: 65 %

## Métricas

| Categoría | Precisión | Recall | F1-score |
|---|---:|---:|---:|
| LANCHAS | 0.69 | 0.90 | 0.78 |
| RÁPIDOS | 0.67 | 0.60 | 0.63 |
| FERRY | 0.54 | 0.70 | 0.61 |
| OTROS | 0.80 | 0.40 | 0.53 |

## Backend
Django con SQLite.

Endpoint: POST /api/clasificaciones/

## Frontend
Desde frontend ejecutar:
npm install
npm run dev

## Android
Aplicación móvil con clasificación local mediante TensorFlow Lite.

## Resultados
Los archivos de evaluación se encuentran en:
ml/teachable-machine/resultados/

- matriz_confusion.png
- resultados_40_fotografias.csv
- informe_evaluacion.txt

## Declaración de uso de IA
Se utilizó inteligencia artificial como herramienta de apoyo durante el desarrollo, revisión y solución de problemas técnicos del proyecto.
