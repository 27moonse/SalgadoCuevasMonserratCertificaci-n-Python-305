try:
    numero1=int(input("Ingresa el primer numero:"))
    numero2=int(input("Ingresa el segundo numero:"))

    suma=numero1+numero2
    resta=numero1-numero2
    multiplicacion=numero1*numero2
    division=numero1/numero2

except ValueError:
    print("Solo tienes que introducir numeros")
except ZeroDivisionError:
    print("No se puede dividir entre cero")
else:
    print("El resultado de la suma es", suma)
    print("El resultado de la resta es", resta)
    print("El resultado de la multiplicacion es", multiplicacion)
    print("El resultado de la division es", division)
finally:
    print("Programa Terminado, asi como mi relación")