"""Demuestra como crear, verificar y eliminar un archivo de prueba"""
import os 
from tempfile import TemporaryDirectory
#CREA UNA CARPETA TEMPORAL QUE SE LIMPIA AL SALIR DEL BLOQUE with
with TemporaryDirectory() as carpeta:
    #construye la ruta de borrador.txt dentro de la carpeta temporal
    ruta = os.path.join(carpeta, "borrador.txt")

    #el modo "x" crea un archivo nuevo y evita sobreecribir uno existente
    with open(ruta, "x", encoding="utf-8") as archivo:
        archivo.write("Prueba de eliminacion\n")

    #exists() comprueba si la ruta existe e isfile() si es un archivo
    print("Existe:", os.path.exists(ruta))
    print("Es un archivo:", os.path.isfile(ruta))

    #el bloque with de open() ya cerro el archivo. Ahora se puede eliminar
    os.remove(ruta)
    print("Existe despues:", os.path.exists(ruta))
