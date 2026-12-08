def factorial(numero):
    if numero < 0:
        raise ValueError("eL NUMERO NO DEBE DE SER NEGATIVO")
    elif numero == 0:
        return 1
    else:
        return numero*factorial(numero-1)
try:
    factorial(-3)
except ValueError as e:
    print("Ocurrio un error")
print(factorial(0))
print(factorial(1))