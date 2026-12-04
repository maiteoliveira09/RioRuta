# 🚤 RíoRutas – Clasificador de embarcaciones 

## 1. Descripción del proyecto

RíoRutas es un proyecto de software que utiliza Inteligencia Artificial para identificar y clasificar embarcaciones mediante fotografías. Está desarrollado con una aplicación web en React, una aplicación móvil Android y un servicio backend en Django REST Framework.

El sistema permite seleccionar o capturar una fotografía de una embarcación, analizarla mediante un modelo de aprendizaje automático y mostrar la clase identificada junto con su nivel de confianza.

Además, registra las clasificaciones realizadas desde la web y Android para consultar el historial de resultados.

## 2. Objetivo general

Desarrollar un sistema de clasificación de embarcaciones utilizando Inteligencia Artificial, integrando una aplicación web y una aplicación móvil Android con un servicio backend para almacenar y consultar los resultados.

## 3. Clases de clasificación

El modelo trabaja con cuatro categorías:

| Clase | Descripción |
|---|---|
| `lancha` | Embarcaciones tipo lancha. |
| `rapido` | Embarcaciones rápidas. |
| `ferry` | Embarcaciones destinadas al transporte de pasajeros. |
| `otro` | Otros tipos de embarcaciones. |

## 4. Tecnologías utilizadas

### Frontend
- React.
- Vite.
- JavaScript.
- TensorFlow.js.
- CSS.

### Backend
- Python.
- Django.
- Django REST Framework.
- SQLite.

### Inteligencia Artificial
- Google Teachable Machine.
- TensorFlow.
- TensorFlow Lite.
- Modelo de clasificación de imágenes.

### Aplicación móvil
- Android Studio.
- Kotlin.
- TensorFlow Lite.
- Retrofit.

### Control de versiones
- Git.
- GitHub.

## 5. Entrenamiento del modelo

El modelo de clasificación fue preparado utilizando Google Teachable Machine.

**Configuración del entrenamiento:**

| Parámetro | Valor |
|---|---|
| Tipo de proyecto | Imagen estándar |
| Clases | 4 |
| Fotografías de entrenamiento | 240 |
| Fotografías por clase | 60 |
| Épocas | 50 |
| Batch size | 16 |
| Learning rate | 0.001 |

Se utilizaron 40 fotografías adicionales para realizar la evaluación, distribuidas en 10 imágenes por cada clase.

Las imágenes de evaluación se mantuvieron separadas de las fotografías de entrenamiento.

## 6. Evaluación del modelo

Se realizó una evaluación con 40 fotografías de prueba para comprobar el funcionamiento del clasificador.

**Resultado general:**

| Indicador | Resultado |
|---|---:|
| Fotografías evaluadas | 40 |
| Clasificaciones correctas | 26 |
| Clasificaciones incorrectas | 14 |
| Exactitud general | 65 % |

### Resultados por clase

| Clase | Correctas | Evaluadas | Porcentaje correcto |
|---|---:|---:|---:|
| Lancha | 9 | 10 | 90 % |
| Rápido | 6 | 10 | 60 % |
| Ferry | 7 | 10 | 70 % |
| Otro | 4 | 10 | 40 % |
| **Total** | **26** | **40** | **65 %** |

### Matriz de confusión

La siguiente matriz corresponde a la evaluación externa realizada con las 40 fotografías de prueba. Las filas representan las clases reales y las columnas las clases predichas.

| Real / Predicha | Lancha | Rápido | Ferry | Otro |
|---|---:|---:|---:|---:|
| Lancha | 9 | 0 | 0 | 1 |
| Rápido | 0 | 6 | 4 | 0 |
| Ferry | 2 | 1 | 7 | 0 |
| Otro | 2 | 2 | 2 | 4 |

La clase con menor porcentaje de aciertos fue `otro`, con 4 de 10 fotografías correctamente identificadas. También se observaron confusiones entre las clases rápido y ferry.

**Evidencia de evaluación:**

`ml/teachable-machine/resultados/matriz_confusion.png`

`ml/teachable-machine/resultados/informe_evaluacion.txt`

`ml/teachable-machine/resultados/resultados_40_fotografias.csv`

## 7. Funcionamiento de la aplicación web

La aplicación web permite:

1. Ingresar al módulo de clasificación.
2. Seleccionar una fotografía de una embarcación.
3. Procesar la imagen mediante el modelo de Inteligencia Artificial.
4. Mostrar la clase identificada.
5. Mostrar el porcentaje de confianza.
6. Guardar el resultado en el backend.
7. Consultar el historial de las últimas clasificaciones.

El modelo TensorFlow.js se encuentra en:

`frontend/public/modelo-embarcaciones/`

Contiene:
- `model.json`
- `metadata.json`
- `weights.bin`

## 8. Funcionamiento de la aplicación Android

La aplicación Android permite realizar clasificaciones utilizando el modelo TensorFlow Lite instalado localmente.

Sus principales funciones son:

- Seleccionar una fotografía.
- Procesar la imagen en el dispositivo.
- Identificar el tipo de embarcación.
- Mostrar el resultado y su confianza.
- Enviar el resultado al backend para su almacenamiento.

El archivo APK generado se encuentra en:

`ml/teachable-machine/resultados/RioRutas-Android.apk`

## 9. Backend y API

El backend fue desarrollado con Django REST Framework y utiliza SQLite para almacenar las clasificaciones.

**Endpoint principal:**

`/api/clasificaciones/`

| Método | Función |
|---|---|
| GET | Consultar las clasificaciones registradas. |
| POST | Registrar una nueva clasificación. |

Cada registro almacena:
- Tipo de embarcación.
- Nivel de confianza.
- Origen de la clasificación (web o android).
- Fecha del registro.

La API valida que la confianza se encuentre entre 0 y 1.

## 10. Estructura del proyecto

```text
RioRuta/
│
├── frontend/
│   ├── public/
│   │   └── modelo-embarcaciones/
│   │       ├── model.json
│   │       ├── metadata.json
│   │       └── weights.bin
│   ├── src/
│   │   ├── main.jsx
│   │   ├── pages/
│   │   │   ├── ClasificarFoto.jsx
│   │   │   └── EstimarTiempo.jsx
│   │   └── styles.css
│   └── package.json
│
├── riorutas-ml/
│   ├── config/
│   ├── prediccion/
│   ├── vision/
│   ├── manage.py
│   ├── requirements.txt
│   └── db.sqlite3
│
├── ml/
│   ├── entrenar_modelo.py
│   ├── exportar.sql
│   ├── viajes.csv
│   └── teachable-machine/
│       ├── prueba/
│       └── resultados/
│           ├── RioRutas-Android.apk
│           ├── matriz_confusion.png
│           ├── informe_evaluacion.txt
│           └── resultados_40_fotografias.csv
│
├── .gitignore
└── README.md
```

## 11. Instalación y ejecución

### Requisitos
- Python instalado.
- Node.js y npm.
- Git.
- Android Studio para ejecutar la aplicación móvil.

### Ejecutar el backend

Desde la carpeta principal del proyecto:

```powershell
cd riorutas-ml
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```

El backend estará disponible en:

`http://localhost:8000/`

### Ejecutar el frontend

Abrir otra terminal:

```powershell
cd frontend
npm install
npm run dev
```

La aplicación web estará disponible en:

`http://localhost:5173/`

El módulo de clasificación se encuentra en:

`http://localhost:5173/clasificar`

## 12. Evidencias del proyecto

Se incluyen los siguientes archivos de evidencia:

- Fotografías utilizadas para las pruebas.
- Matriz de confusión de la evaluación.
- Informe de resultados.
- Archivo CSV con las predicciones.
- Aplicación Android en formato APK.
- Modelo de clasificación exportado para TensorFlow.js.

## 13. Proyecto en Google Teachable Machine

**Plataforma utilizada:** Google Teachable Machine.

**Enlace del proyecto compartido:** PENDIENTE DE AGREGAR EL ENLACE PÚBLICO DEL PROYECTO.

## 14. Uso de Inteligencia Artificial

La Inteligencia Artificial se utilizó como parte del desarrollo del proyecto para apoyar la clasificación automática de imágenes, el entrenamiento y la evaluación del modelo, así como la integración de los componentes del sistema.

La declaración sobre el uso de IA para seleccionar, generar o etiquetar las fotografías debe completarse de acuerdo con lo que realmente realizó el equipo.

## 15. Conclusiones

- Se desarrolló un clasificador de embarcaciones con cuatro categorías.
- Se integró el modelo de Inteligencia Artificial en una aplicación web y una aplicación Android.
- Se implementó un backend para registrar y consultar los resultados.
- Se evaluó el modelo con 40 fotografías independientes, obteniendo una exactitud general del 65 %.
- Los resultados permiten identificar oportunidades de mejora, principalmente en la clasificación de la categoría `otro`.

## 16. Repositorio

**GitHub:** https://github.com/maiteoliveira09/RioRuta

**Proyecto:** RíoRutas – Clasificador de embarcaciones con Inteligencia Artificial.

**Desarrollo:** React, Django, TensorFlow y Android.