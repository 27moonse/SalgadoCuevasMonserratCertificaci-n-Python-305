try:
    #Ejemplo 1 sin manejo de excepsiones
    numero1=int(input("Ingresa el primer numero:"))
    numero2=int(input("Ingresa el segundo numero:"))
    resultado=numero1/numero2
    print(resultado)
except ZeroDivisionError:
    print("DIVISION ENTRE CERO NO SE PUEDE, ASI QUE PROBLEMA TUYO PAPI")
except ValueError:
    print("SOLO SE INTRODUCE NUMEROS")