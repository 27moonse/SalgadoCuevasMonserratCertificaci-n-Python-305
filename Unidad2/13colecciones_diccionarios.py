#creando un diccionario en python
persona={
    "nombre":"Rubi",
    "edad":20,
    "profesion":"Diseñadora",
    "estudiante":False
}
print(persona)
#accediendo a un valor en especifico
print(persona["nombre"])
#se puede usar el metodo .get()
#es util porque no da error si la clave no existe
print(persona.get("edad"))
#modificar un valor existente
persona["edad"]=29
print(persona.get("edad"))
#agregar un par (clave:valor)
persona["ciudad"]="San Pepe Ranch"
print(persona)
#recorrer un diccionario con un bucle
for clave,valor in persona.items():
    print(f"{clave}:{valor}")
