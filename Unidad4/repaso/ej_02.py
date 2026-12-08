"""GENERANDO UNA EXCEPSION---Monserrat Salgado Cuevas--"""
entradas = ("12", "doce", "0", "101", "25", "8", "3.5", "1", "100")
total_de_piezas = 0
entradas_aceptadas = 0

for texto in entradas:
    try: 
        cantidad = int(texto)

        if cantidad >= 1 and cantidad <= 100:
            print("Aceptada")
            total_de_piezas = total_piezas + cantidad
            entradas_aceptadas = entradas_aceptadas + 1
        else:
            print("Rechazada por cantidad fuera de rango")
            except ValueError:
                print("Rechazada por formato")
            finally:
                print("Fin del intento")
print("Total de piezas:", total_de_piezas)
print("Entradas aceptadas:", entradas_aceptadas)
