#cadenas y concatenacion con (+)
Cadena1= 'Hola'
Cadena2= "Mundo"
multilinea= """Esto es una cadena
de varias lineas"""
print(Cadena1 + Cadena2 + multilinea)
#Cadenas y repiticion
eco="JA"*8
print(eco)
#cambiar una cadena de minuscula a mayuscula
tu_nombre='Monse'
print(tu_nombre.upper())
#cambiar una cadena de mayuscula a minuscula
print(tu_nombre.lower())
#reemplazar texto en una cadena
frase="Me gusta programacion"
print(frase.replace("programacion","matematicas"))
#formato de cadenas (F-String)
edad=16
Nombre='Monse'
mensaje=f"Hola, me llamo {Nombre} y tengo\n{edad}años"
print(mensaje)
#contar los caracteres de una cadena
texto="¡FELECIDADES POR AUN CONTINUAR EN EL CECYRANCH!"
cantidad_caracteres=len(texto)
print(cantidad_caracteres)
#comprobar si un texto continene una paabra
oracion="Aprender python es divertido"
if "java" in oracion:
    print("Encontrado")
else:
    print("No esta")
#Validar contenido de una cadena
nlista="7R"
print(nlista.isalpha())
print(nlista.isdigit())