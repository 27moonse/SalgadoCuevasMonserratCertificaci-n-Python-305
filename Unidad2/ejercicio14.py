def mostrar_pares(numeros):
    for numero in numeros:
        if numero % 2 == 0:
            print(numero)
    print("Revision terminada")
mostrar_pares([-2, -7, -5, -6, 4, 8, 10])