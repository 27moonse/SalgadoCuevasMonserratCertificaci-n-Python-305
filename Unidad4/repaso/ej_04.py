"""GENERANDO UNA EXCEPSION---Monserrat Salgado Cuevas--"""
def convertir_a_metros(texto):
    try:
        centimetros = float(texto)
    except ValueError:
        print("Error: ingresa un valor numérico válido")
    else:
        metros = centimetros / 100
        print(metros)

convertir_a_metros("250")
convertir_a_metros("dos")