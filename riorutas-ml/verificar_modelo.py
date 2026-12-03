import tensorflow as tf
from pathlib import Path

modelo = Path(r"C:\Users\Administrador\AndroidStudioProjects\RioRutaAndroid\app\src\main\assets\model_unquant.tflite")

print("\n--- VERSION DE TENSORFLOW ---")
print(tf.__version__)

print("\n--- INFORMACION DEL MODELO ANDROID ---")
interpreter = tf.lite.Interpreter(model_path=str(modelo))
interpreter.allocate_tensors()

for entrada in interpreter.get_input_details():
    print("ENTRADA:", entrada["shape"], entrada["dtype"])

for salida in interpreter.get_output_details():
    print("SALIDA:", salida["shape"], salida["dtype"])

print("\n--- FOTOGRAFIAS DE PRUEBA ---")
base = Path(r"C:\Users\Administrador\Documents\RioRuta\ml\teachable-machine\prueba")

for clase in ["lancha", "rapido", "ferry", "otro"]:
    carpeta = base / clase
    fotos = list(carpeta.glob("*")) if carpeta.exists() else []
    print(f"{clase}: {len(fotos)} fotografías")
