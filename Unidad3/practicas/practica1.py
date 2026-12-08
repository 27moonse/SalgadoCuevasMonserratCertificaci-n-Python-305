plantilla = "|nombre|{}|edad|{}|peso|{:.2f}"
nombre = "Luis"
edad = 17
peso = 64
expresion = plantilla.format(nombre, edad, peso)
print(expresion)
