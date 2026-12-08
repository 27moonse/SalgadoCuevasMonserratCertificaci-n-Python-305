try:
    precio=120
    total=precio + 30
except ValueError:
    print(f"Escribe los datos correctamente")
print(f"El total es {total}")