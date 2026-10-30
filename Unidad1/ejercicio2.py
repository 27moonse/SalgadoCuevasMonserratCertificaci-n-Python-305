try:
    alumnos=["Vanessa", "Emmanuel", "Julio", "Paola", "Rosalia", "Francisco", "Adriana", "Maximiliano", "Juan Carlos"]
    print(alumnos)
    calificaciones=[8,9,7,10,8,6,9,7,10]

    print("Lista de alumnos y calificaciones")
    print(alumnos[0], calificaciones[0])
    print(alumnos[1], calificaciones[1])
    print(alumnos[2], calificaciones[2])
    print(alumnos[3], calificaciones[3])
    print(alumnos[4], calificaciones[4])
    print(alumnos[5], calificaciones[5])
    print(alumnos[6], calificaciones[6])
    print(alumnos[7], calificaciones[7])
    print(alumnos[8], calificaciones[8])

    print("Indices impares:")
    print(1,3,5,7)

except IndexError:
    print("Error: El indice esta fuera del rango de la lista")
