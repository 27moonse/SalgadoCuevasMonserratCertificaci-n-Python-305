"""Eliminar un borrador y avisar si el archivo no existe"""
import os #permite eliminar un archivo con os.remove
try:
    #buscar el archivo en la carpeta de trabajo e intentar eliminar 
    os.remove("borrador.txt")
except FileExistsError:
    #Si python no encuentra el archivo muestra este aviso
    print("El archivo ya no existe")
