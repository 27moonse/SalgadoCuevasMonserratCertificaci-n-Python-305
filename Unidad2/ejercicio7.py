# EL MAPA DEL TESORO
mapa = [
    [".", ".", ".", "."],
    [".", "B", ".", "."],
    [".", ".", ".", "."],
    [".", ".", "A", "."],
]

filas = len(mapa)
columnas = len(mapa[0])  # Obtiene el número de columnas correctamente

# RECORRIENDO LA MATRIZ CON CICLOS ANIDADOS
# CICLO EXTERNO PARA MANEJAR FILAS(i)
for i in range(filas):
    # CICLO INTERNO PARA MANEJAR COLUMNAS(j)
    for j in range(columnas):
        # VERIFICAMOS SI ENCONTRAMOS EL TESORO A
        if mapa[i][j] == "A":
            print(f"Tesoro encontrado en la posicion [{i}][{j}]")

        # VERIFICAMOS SI ENCONTRAMOS EL TESORO B
        if mapa[i][j] == "B":
            print(f"Tesoro encontrado en la posicion [{i}][{j}]")