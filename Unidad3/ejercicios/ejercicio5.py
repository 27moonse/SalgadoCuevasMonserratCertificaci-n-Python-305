#EJEMPLO CON X CREAR UN ARCHIVO NUEVO, SI EL ARCHIVO YA EXISTE SE GENERA ERROR
try:
    with open("asistentes.txt", "x", encoding="utf-8") as archivo:
        archivo.write("ORGULLOSAMENTE PROGRAMADORES SI SEÑOR\n")
        archivo.write("ULALA\n")
        print("Archivo creado")
except FileExistsError:
    print("El archivo ya existe")