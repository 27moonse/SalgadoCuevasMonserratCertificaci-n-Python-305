"""Crea un archivo y abrelo antes de entrar al try"""
archivo= open("registro.txt", "w", encoding="utf-8")
try:
    archivo.write("Inicio de la sesion \n")
finally:
    archivo.close
print(archivo.closed)